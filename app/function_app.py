"""
Azure Functions v2 - Refactored
Subscription Order Processing with Camunda Integration

This is a clean, maintainable FaaS implementation following best practices:
- Clear separation of concerns
- Dependency injection (config passed to services)
- Comprehensive error handling
- Proper logging
- Testable code structure

Features:
- Email confirmation after successful subscription order
- Camunda BPMN process integration
- Azure Subscription Management API
- Graceful degradation (SMTP optional)
"""

import azure.functions as func
import json
import logging
import requests
import time
import uuid
from typing import Dict, Any
from datetime import datetime
from zoneinfo import ZoneInfo

# Internal imports
from config import Config
from services.validators import SubscriptionInputValidator
from services.azure_subscription import AzureSubscriptionService
from services.camunda_worker import CamundaExternalTaskWorker
from services.email_service import (
    send_email_notification,
    generate_confirmation_email_html,
    generate_confirmation_email_text
)
from utils import create_session_with_retry, IdempotencyCache

# ============================================================================
# Global Configuration and Logger
# ============================================================================

logger = logging.getLogger(__name__)
app = func.FunctionApp()

# Initialize configuration
config = Config()

# Validate configuration on startup
config_errors = config.validate()
if config_errors:
    logger.warning(f"Configuration issues: {config_errors}")

logger.info(f"Application started with config: {config.log_config()}")

# Initialize idempotency cache
_idempotency_cache = IdempotencyCache()


# ============================================================================
# FUNCTION 1: StartProcess - HTTP Trigger
# ============================================================================

@app.function_name(name="StartProcess")
@app.route(route="start_process", methods=["POST", "OPTIONS"], auth_level=func.AuthLevel.ANONYMOUS)
def start_process_handler(req: func.HttpRequest) -> func.HttpResponse:
    """
    Public API endpoint to start Camunda process from frontend
    POST /start_process - Start subscription order process
    """
    
    # Handle CORS preflight
    if req.method == "OPTIONS":
        return func.HttpResponse(
            status_code=200,
            headers={
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "POST, OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type"
            }
        )
    
    logging.info('StartProcess: Received subscription order request')
    
    try:
        data = req.get_json()
        
        # Validate input
        validation_errors = SubscriptionInputValidator.validate_order_request(data)
        if validation_errors:
            logging.warning(f"Validation errors: {validation_errors}")
            return func.HttpResponse(
                json.dumps({
                    "success": False,
                    "error": "Validation failed",
                    "validationErrors": validation_errors
                }),
                status_code=400,
                mimetype="application/json"
            )
        
        # Check idempotency
        idempotency_key = IdempotencyCache.generate_key(data)
        cached_response = _idempotency_cache.get(idempotency_key)
        if cached_response:
            return cached_response
        
        # Build Camunda payload
        camunda_payload = {
            "variables": {
                "subscriptionName": {"value": data.get("subscriptionName", ""), "type": "String"},
                "responsible": {"value": data.get("responsible", ""), "type": "String"},
                "responsibleEmail": {"value": data.get("responsibleEmail", ""), "type": "String"},
                "orgunit": {"value": data.get("orgunit", ""), "type": "String"},
                "cost_center": {"value": data.get("cost_center", ""), "type": "String"},
                "subscriptionType": {"value": data.get("subscriptionType", "devtest"), "type": "String"},
                "workload": {"value": data.get("workload", "DevTest"), "type": "String"},
                "environments": {"value": data.get("environments", ""), "type": "String"},
                "termsAgreed": {"value": data.get("termsAgreed", False), "type": "Boolean"}
            }
        }
        
        # Start process in Camunda
        start_process_url = f"{config.CAMUNDA_URL}/process-definition/key/{config.CAMUNDA_PROCESS_KEY}/start"
        logging.info(f"Forwarding request to Camunda: {start_process_url}")
        
        session = create_session_with_retry(max_retries=3)
        response = session.post(
            start_process_url,
            json=camunda_payload,
            headers={'Content-Type': 'application/json'},
            timeout=config.REQUEST_TIMEOUT
        )
        
        if response.ok:
            result = response.json()
            process_instance_id = result.get("id", "N/A")
            logging.info(f"Process started successfully: {process_instance_id}")
            
            success_response = func.HttpResponse(
                json.dumps({
                    "processInstanceId": process_instance_id,
                    "success": True
                }),
                status_code=200,
                mimetype="application/json"
            )
            
            # Cache successful response
            _idempotency_cache.set(idempotency_key, success_response)
            return success_response
        else:
            error_msg = f"Camunda returned status {response.status_code}"
            try:
                error_data = response.json()
                error_msg = error_data.get('message', error_msg)
            except:
                pass
            
            logging.error(f"Camunda error: {error_msg}")
            return func.HttpResponse(
                json.dumps({"error": error_msg, "success": False}),
                status_code=response.status_code,
                mimetype="application/json"
            )
            
    except requests.exceptions.RequestException as e:
        logging.error(f"Network error connecting to Camunda: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": f"Could not connect to Camunda: {str(e)}", "success": False}),
            status_code=503,
            mimetype="application/json"
        )
    except Exception as e:
        logging.error(f"Error in StartProcess: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": str(e), "success": False}),
            status_code=500,
            mimetype="application/json"
        )


# ============================================================================
# FUNCTION 2: SubscriptionWorker - Timer Trigger
# ============================================================================

@app.function_name(name="SubscriptionWorker")
@app.timer_trigger(schedule="*/30 * * * * *", arg_name="mytimer", run_on_startup=False)
def subscription_worker_handler(mytimer: func.TimerRequest) -> None:
    """
    External Task Worker - Polls Camunda every 30 seconds
    Creates Azure subscriptions for pending Camunda external tasks
    """
    logger.info("SubscriptionWorker: Triggered")
    
    try:
        worker = CamundaExternalTaskWorker(config.CAMUNDA_URL, config.WORKER_ID)
        tasks = worker.fetch_and_lock(config.EXTERNAL_TASK_TOPIC, config.EXTERNAL_TASK_LOCK_DURATION)
        
        if not tasks:
            logger.debug("No tasks available")
            return
        
        logger.info(f"Found {len(tasks)} task(s)")
        
        for task in tasks:
            _process_subscription_task(task, worker)
        
        logger.info("SubscriptionWorker: Cycle completed")
        
    except Exception as e:
        logger.error(f"Error in SubscriptionWorker: {e}")


def _process_subscription_task(task: Dict[str, Any], worker: CamundaExternalTaskWorker) -> None:
    """Process a single subscription creation task"""
    task_id = task.get("id")
    logger.info(f"Processing task: {task_id}")
    
    try:
        variables = task.get("variables", {})
        subscription_name = variables.get("subscriptionName", {}).get("value", "Unknown")
        workload = variables.get("workload", {}).get("value", "DevTest")
        responsible = variables.get("responsible", {}).get("value", "")
        responsible_email = variables.get("responsibleEmail", {}).get("value", "")
        orgunit = variables.get("orgunit", {}).get("value", "")
        cost_center = variables.get("cost_center", {}).get("value", "")
        
        logger.info(f"   Subscription: {subscription_name}")
        logger.info(f"   Workload: {workload}")
        logger.info(f"   Responsible: {responsible}")
        
        # Create subscription service and execute
        service = AzureSubscriptionService(config, simulation_mode=config.SIMULATION_MODE)
        result = service.create_subscription(
            subscription_name=subscription_name,
            workload=workload,
            responsible=responsible,
            responsible_email=responsible_email,
            orgunit=orgunit,
            cost_center=cost_center
        )
        
        if result.get("success"):
            camunda_result = {
                "subscriptionId": result.get("subscription_id"),
                "subscriptionStatus": "Active",
                "message": result.get("message"),
                "simulationMode": str(result.get("simulation_mode"))
            }
            worker.complete_task(task_id, camunda_result)
            logger.info(f"Task {task_id} completed successfully")
        else:
            error_msg = result.get("error", "Unknown error")
            logger.error(f"Subscription creation failed: {error_msg}")
            worker.fail_task(task_id, error_msg, retries=3)
        
    except Exception as e:
        error_msg = f"Failed to process task: {str(e)}"
        logger.error(error_msg)
        worker.fail_task(task_id, error_msg, retries=3)


# ============================================================================
# FUNCTION 3: Health - Health Check Endpoint
# ============================================================================

@app.function_name(name="Health")
@app.route(route="health", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    """
    Health check endpoint for liveness/readiness probes
    GET /health - Returns health status of function and dependencies
    """
    try:
        # Check Camunda connectivity
        camunda_healthy = False
        
        if config.CAMUNDA_URL:
            try:
                health_url = f"{config.CAMUNDA_URL}/engine/default/metrics"
                response = requests.get(health_url, timeout=config.HEALTH_CHECK_TIMEOUT)
                camunda_healthy = response.status_code == 200
            except Exception as e:
                logger.warning(f"Camunda health check failed: {e}")
                camunda_healthy = False
        
        health_data = {
            "status": "healthy" if camunda_healthy else "degraded",
            "timestamp": datetime.now().isoformat(),
            "version": "2.0.0",
            "checks": {
                "camunda": "healthy" if camunda_healthy else "unhealthy",
                "function": "healthy",
                "simulation_mode": config.SIMULATION_MODE
            }
        }
        
        status_code = 200 if camunda_healthy else 503
        
        return func.HttpResponse(
            json.dumps(health_data),
            status_code=status_code,
            mimetype="application/json"
        )
        
    except Exception as e:
        logger.error(f"Health check error: {e}")
        return func.HttpResponse(
            json.dumps({
                "status": "unhealthy",
                "error": str(e)
            }),
            status_code=503,
            mimetype="application/json"
        )


# ============================================================================
# FUNCTION 4: ProcessStatus - Get Process Instance Status
# ============================================================================

@app.function_name(name="ProcessStatus")
@app.route(route="process-status/{processInstanceId}", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def get_process_status(req: func.HttpRequest) -> func.HttpResponse:
    """
    Get status of a Camunda process instance
    GET /process-status/{processInstanceId} - Returns current status
    """
    try:
        process_instance_id = req.route_params.get("processInstanceId")
        
        if not process_instance_id:
            return func.HttpResponse(
                json.dumps({"error": "Missing processInstanceId"}),
                status_code=400,
                mimetype="application/json"
            )
        
        # Query process instance from Camunda
        status_url = f"{config.CAMUNDA_URL}/process-instance/{process_instance_id}"
        
        session = create_session_with_retry(max_retries=2)
        response = session.get(
            status_url,
            headers={'Content-Type': 'application/json'},
            timeout=config.REQUEST_TIMEOUT
        )
        
        if response.ok:
            data = response.json()
            return func.HttpResponse(
                json.dumps({
                    "processInstanceId": data.get("id"),
                    "status": "completed" if data.get("ended") else "in-progress",
                    "ended": data.get("ended", False),
                    "endTime": data.get("endTime"),
                    "businessKey": data.get("businessKey"),
                    "completed": data.get("ended", False)
                }),
                status_code=200,
                mimetype="application/json"
            )
        else:
            return func.HttpResponse(
                json.dumps({"error": f"Process not found: {response.status_code}"}),
                status_code=404,
                mimetype="application/json"
            )
            
    except Exception as e:
        logger.error(f"Error getting process status: {e}")
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=500,
            mimetype="application/json"
        )


# ============================================================================
# FUNCTION 5: SendConfirmationEmail - Email Notification
# ============================================================================

@app.function_name(name="SendConfirmationEmail")
@app.route(route="send-confirmation-email", methods=["POST", "OPTIONS"], auth_level=func.AuthLevel.ANONYMOUS)
def send_confirmation_email(req: func.HttpRequest) -> func.HttpResponse:
    """
    Send confirmation email after successful subscription order
    POST /send-confirmation-email - Sends HTML/text email notification
    """
    
    # Handle CORS preflight
    if req.method == "OPTIONS":
        return func.HttpResponse(
            status_code=200,
            headers={
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "POST, OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type"
            }
        )
    
    try:
        logger.info("SendConfirmationEmail: Processing request")
        
        # Parse request
        req_body = req.get_json()
        
        # Validate required fields
        required_fields = ['responsibleEmail', 'subscriptionName', 'projectName', 'environments']
        for field in required_fields:
            if field not in req_body:
                logger.error(f"Missing required field: {field}")
                return func.HttpResponse(
                    json.dumps({"error": f"Missing field: {field}"}),
                    status_code=400,
                    mimetype="application/json"
                )
        
        # Skip email if SMTP not configured
        if not (config.SMTP_HOST and config.SMTP_USER and config.SMTP_PASS and config.MAIL_FROM):
            logger.warning("SMTP not configured - skipping email in development mode")
            return func.HttpResponse(
                json.dumps({"success": True, "message": "Skipped (SMTP not configured)"}),
                status_code=200,
                mimetype="application/json",
                headers={"Access-Control-Allow-Origin": "*"}
            )
        
        # Prepare email
        responsible_email = req_body.get('responsibleEmail')
        second_email = req_body.get('secondResponsibleEmail')
        
        subject = f"[CONFIRMATION] Azure Subscription Order: {req_body.get('subscriptionName')}"
        html_body = generate_confirmation_email_html(req_body)
        text_body = generate_confirmation_email_text(req_body)
        
        # Collect recipients and send email (HTML + text)
        recipients = [responsible_email]
        if second_email:
            recipients.append(second_email)

        logger.info(f"Attempting to send confirmation email via SMTP host {config.SMTP_HOST} to {recipients}")

        success = send_email_notification(
            smtp_host=config.SMTP_HOST,
            smtp_port=config.SMTP_PORT,
            smtp_user=config.SMTP_USER,
            smtp_pass=config.SMTP_PASS,
            mail_from=config.MAIL_FROM,
            to_emails=recipients,
            subject=subject,
            body=text_body,
            html_body=html_body
        )
        
        if success:
            logger.info(f"Confirmation email sent to {responsible_email}")
            return func.HttpResponse(
                json.dumps({"success": True, "message": "Email sent successfully"}),
                status_code=200,
                mimetype="application/json",
                headers={"Access-Control-Allow-Origin": "*"}
            )
        else:
            # Email is non-critical, don't fail the order
            return func.HttpResponse(
                json.dumps({"success": True, "message": "Order received (email delivery failed)"}),
                status_code=200,
                mimetype="application/json",
                headers={"Access-Control-Allow-Origin": "*"}
            )
    
    except Exception as e:
        logger.error(f"Error in SendConfirmationEmail: {str(e)}")
        # Non-critical operation
        return func.HttpResponse(
            json.dumps({"success": True, "message": "Order received (email service unavailable)"}),
            status_code=200,
            mimetype="application/json",
            headers={"Access-Control-Allow-Origin": "*"}
        )
