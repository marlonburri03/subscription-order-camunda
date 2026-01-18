# Standard library imports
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
     generate_order_received_email_html,
    generate_order_received_email_text,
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
                "projectName": {"value": data.get("projectName", ""), "type": "String"},
                "responsible": {"value": data.get("firstResponsibleName", ""), "type": "String"},
                "responsibleEmail": {"value": data.get("firstResponsibleEmail", ""), "type": "String"},
                "secondResponsible": {"value": data.get("secondResponsibleName", ""), "type": "String"},
                "secondResponsibleEmail": {"value": data.get("secondResponsibleEmail", ""), "type": "String"},
                "orgunit": {"value": data.get("orgunit", ""), "type": "String"},
                "cost_center": {"value": data.get("cost_center", ""), "type": "String"},
                "subscriptionType": {"value": data.get("subscriptionType", "devtest"), "type": "String"},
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
            
            # Send immediate confirmation email to customer
            _send_order_received_email(data)
            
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
@app.timer_trigger(schedule="*/5 * * * * *", arg_name="mytimer", run_on_startup=True)
def subscription_worker_handler(mytimer: func.TimerRequest) -> None:
    """
    External Task Worker - Polls Camunda every 5 seconds
    Creates Azure subscriptions for pending Camunda external tasks
    Starts automatically on function app startup
    """
    logger.info("=====================================")
    logger.info("SubscriptionWorker: Triggered")
    logger.info(f"Camunda URL: {config.CAMUNDA_URL}")
    logger.info(f"Topic: {config.EXTERNAL_TASK_TOPIC}")
    logger.info(f"Worker ID: {config.WORKER_ID}")
    logger.info("=====================================")
    
    try:
        worker = CamundaExternalTaskWorker(config.CAMUNDA_URL, config.WORKER_ID)
        logger.info("Fetching tasks from Camunda...")
        tasks = worker.fetch_and_lock(config.EXTERNAL_TASK_TOPIC, config.EXTERNAL_TASK_LOCK_DURATION)
        
        if not tasks:
            logger.info("No tasks available - waiting for next cycle")
            return
        
        logger.info(f"Found {len(tasks)} task(s) to process")
        
        for task in tasks:
            _process_subscription_task(task, worker)
        
        logger.info("SubscriptionWorker: Cycle completed successfully")
        
    except Exception as e:
        logger.error(f"Error in SubscriptionWorker: {e}", exc_info=True)


def _process_subscription_task(task: Dict[str, Any], worker: CamundaExternalTaskWorker) -> None:
    """Process a single subscription creation task"""
    task_id = task.get("id")
    logger.info(f"Processing task: {task_id}")
    
    try:
        variables = task.get("variables", {})
        logger.info(f"Task variables: {list(variables.keys())}")
        
        subscription_name = variables.get("subscriptionName", {}).get("value", "Unknown")
        subscription_type = variables.get("subscriptionType", {}).get("value", "devtest")
        environments = variables.get("environments", {}).get("value", "")
        responsible = variables.get("responsible", {}).get("value", "")
        responsible_email = variables.get("responsibleEmail", {}).get("value", "")
        orgunit = variables.get("orgunit", {}).get("value", "")
        cost_center = variables.get("cost_center", {}).get("value", "")
        
        logger.info(f"   Subscription: {subscription_name}")
        logger.info(f"   Type: {subscription_type}")
        logger.info(f"   Environments: {environments}")
        logger.info(f"   Responsible: {responsible} <{responsible_email}>")
        logger.info(f"   Org Unit: {orgunit}, Cost Center: {cost_center}")
        
        # Create subscription service and execute
        logger.info("Creating Azure Subscription Service...")
        service = AzureSubscriptionService(config, simulation_mode=config.SIMULATION_MODE)
        
        logger.info(f"Calling create_subscription (simulation={config.SIMULATION_MODE})...")
        result = service.create_subscription(
            subscription_name=subscription_name,
            subscription_type=subscription_type,
            environments=environments,
            responsible=responsible,
            responsible_email=responsible_email,
            orgunit=orgunit,
            cost_center=cost_center
        )
        
        logger.info(f"Subscription creation result: {result.get('success')}")
        
        if result.get("success"):
            camunda_result = {
                "subscriptionId": result.get("subscription_id"),
                "subscriptionStatus": "Active",
                "message": result.get("message"),
                "simulationMode": str(result.get("simulation_mode"))
            }
            logger.info(f"Completing task {task_id} with result: {camunda_result}")
            worker.complete_task(task_id, camunda_result)
            logger.info(f"Task {task_id} completed successfully")
            
            # Check if this is after approval or initial order
            is_approved = variables.get("approved", {}).get("value", False)
            
            if is_approved:
                # Send confirmation email after approval
                _send_confirmation_email_after_task(variables)
            else:
                logger.info("Skipping order-received email here; handled by dedicated OrderReceivedEmailWorker")
        else:
            error_msg = result.get("error", "Unknown error")
            logger.error(f"Subscription creation failed: {error_msg}")
            worker.fail_task(task_id, error_msg, retries=3)
        
    except Exception as e:
        error_msg = f"Failed to process task: {str(e)}"
        logger.error(f"{error_msg}", exc_info=True)
        worker.fail_task(task_id, error_msg, retries=3)


def _send_confirmation_email_after_task(variables: Dict[str, Any]) -> None:
    """Send confirmation email after successful subscription creation"""
    try:
        logger.info("=== CONFIRMATION EMAIL FUNCTION CALLED ===")
        logger.info(f"   Variables received: {list(variables.keys())}")
        
        # Extract values from Camunda typed variables
        responsible_email = variables.get("responsibleEmail", {}).get("value", "")
        second_responsible_email = variables.get("secondResponsibleEmail", {}).get("value", "")
        subscription_name = variables.get("subscriptionName", {}).get("value", "")
        responsible = variables.get("responsible", {}).get("value", "")
        second_responsible = variables.get("secondResponsible", {}).get("value", "")
        environments = variables.get("environments", {}).get("value", "")
        orgunit = variables.get("orgunit", {}).get("value", "")
        cost_center = variables.get("cost_center", {}).get("value", "")
        subscription_id = variables.get("subscriptionId", {}).get("value", "")
        
        logger.info(f"   Extracted emails: {responsible_email}, {second_responsible_email}")
        logger.info(f"   Extracted subscription_id: {subscription_id}")
        
        # Generate fake subscription ID in simulation mode if not provided
        if not subscription_id:
            subscription_id = str(uuid.uuid4())
            logger.info(f"   Generated subscription_id (simulation): {subscription_id}")
        
        # Collect both email addresses
        recipients = [addr for addr in [responsible_email, second_responsible_email] if addr]
        
        if not recipients:
            logger.warning("EMAIL SKIPPED: No responsible email found in variables")
            return
        
        # Build email content data
        email_data = {
            "subscriptionName": subscription_name,
            "subscriptionId": subscription_id,
            "responsible": responsible,
            "secondResponsible": second_responsible,
            "responsibleEmail": responsible_email,
            "orgunit": orgunit,
            "projectName": subscription_name,  # Use subscription name as project name
            "environments": environments,
            "cost_center": cost_center
        }
        
        subject = f"[CONFIRMATION] Azure Subscription aktiviert: {subscription_name}"
        html_body = generate_confirmation_email_html(email_data)
        text_body = generate_confirmation_email_text(email_data)
        
        logger.info(f"Sending confirmation email to {recipients}")
        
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
            logger.info(f"Confirmation email sent successfully to {recipients}")
        else:
            logger.warning(f"Failed to send confirmation email to {recipients}")
            
    except Exception as e:
        logger.error(f"Error sending confirmation email: {e}")


def _send_order_received_email(data: Dict[str, Any]) -> None:
    """Send immediate 'order received' acknowledgment email after form submission"""
    try:
        # Collect both responsible email addresses
        first_email = data.get("firstResponsibleEmail", "")
        second_email = data.get("secondResponsibleEmail", "")
        
        recipients = [addr for addr in [first_email, second_email] if addr]
        
        if not recipients:
            logger.warning("EMAIL SKIPPED: No email addresses provided for order received notification")
            return
        
        # Check SMTP configuration with detailed logging
        if not config.SMTP_HOST:
            logger.warning("EMAIL SKIPPED: SMTP_HOST not configured")
            return
        if not config.SMTP_USER:
            logger.warning("EMAIL SKIPPED: SMTP_USER not configured")
            return
        if not config.SMTP_PASS:
            logger.warning("EMAIL SKIPPED: SMTP_PASS not configured")
            return
        if not config.MAIL_FROM:
            logger.warning("EMAIL SKIPPED: MAIL_FROM not configured")
            return
        
        logger.info(f"Attempting to send order received email to: {recipients}")
        logger.info(f"   SMTP Config: {config.SMTP_HOST}:{config.SMTP_PORT} (User: {config.SMTP_USER})")
        
        subscription_name = data.get("subscriptionName", "N/A")
        first_responsible = data.get("firstResponsibleName", "N/A")
        orgunit = data.get("orgunit", "N/A")
        cost_center = data.get("cost_center", "N/A")
        
        subject = f"[RECEIVED] Azure Subscription Order: {subscription_name}"
        
        # Prepare email data
        email_data = {
            "subscriptionName": subscription_name,
            "responsible": first_responsible,
            "responsibleEmail": first_email,
            "orgunit": orgunit,
            "cost_center": cost_center
        }
        
        # Generate email content using template functions
        html_body = generate_order_received_email_html(email_data)
        text_body = generate_order_received_email_text(email_data)
        
        # Send email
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
            logger.info(f"Order received email sent successfully to {recipients}")
        else:
            logger.warning(f"Failed to send order received email to {recipients}")
            
    except Exception as e:
        logger.error(f"Error sending order received email: {e}", exc_info=True)
        logger.info(f"Sending order received acknowledgment email to {recipients}")
        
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
            logger.info(f"Order received email sent successfully to {recipients}")
        else:
            logger.warning(f"Failed to send order received email to {recipients}")
            
    except Exception as e:
        logger.error(f"Error sending order received email: {e}")


def _send_order_received_email_from_variables(variables: Dict[str, Any]) -> None:
    """Send 'order received' email from Camunda variables (used by Worker)"""
    try:
        # Extract email addresses
        first_email = variables.get("responsibleEmail", {}).get("value", "")
        second_email = variables.get("secondResponsibleEmail", {}).get("value", "")
        
        recipients = [addr for addr in [first_email, second_email] if addr]
        
        if not recipients:
            logger.warning("EMAIL SKIPPED: No email addresses in Camunda variables")
            return
        
        # Check SMTP configuration
        if not all([config.SMTP_HOST, config.SMTP_USER, config.SMTP_PASS, config.MAIL_FROM]):
            logger.warning("EMAIL SKIPPED: SMTP not fully configured")
            return
        
        logger.info(f"Sending order received email from Worker to: {recipients}")
        
        subscription_name = variables.get("subscriptionName", {}).get("value", "N/A")
        first_responsible = variables.get("responsible", {}).get("value", "N/A")
        orgunit = variables.get("orgunit", {}).get("value", "N/A")
        cost_center = variables.get("cost_center", {}).get("value", "N/A")
        
        subject = f"[RECEIVED] Azure Subscription Order: {subscription_name}"
        
        email_data = {
            "subscriptionName": subscription_name,
            "responsible": first_responsible,
            "responsibleEmail": first_email,
            "orgunit": orgunit,
            "cost_center": cost_center
        }
        
        html_body = generate_order_received_email_html(email_data)
        text_body = generate_order_received_email_text(email_data)
        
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
            logger.info("Order received email sent from Worker successfully")
        else:
            logger.warning("Failed to send order received email from Worker")
            
    except Exception as e:
        logger.error(f"Error sending order received email from Worker: {e}", exc_info=True)


# ============================================================================
# FUNCTION 3: OrderReceivedEmailWorker - Timer Trigger
# ============================================================================

@app.function_name(name="OrderReceivedEmailWorker")
@app.timer_trigger(schedule="*/5 * * * * *", arg_name="mytimer", run_on_startup=True)
def order_received_email_worker_handler(mytimer: func.TimerRequest) -> None:
    """
    External Task Worker - Polls Camunda every 5 seconds
    Sends order received notification emails for pending external tasks
    Starts automatically on function app startup
    """
    logger.info("=====================================")
    logger.info("OrderReceivedEmailWorker: Triggered")
    logger.info(f"Camunda URL: {config.CAMUNDA_URL}")
    logger.info("Topic: send-order-received-email")
    logger.info(f"Worker ID: {config.WORKER_ID}")
    logger.info("=====================================")
    
    try:
        worker = CamundaExternalTaskWorker(config.CAMUNDA_URL, config.WORKER_ID)
        logger.info("Fetching tasks from Camunda...")
        tasks = worker.fetch_and_lock("send-order-received-email", config.EXTERNAL_TASK_LOCK_DURATION)
        
        if not tasks:
            logger.info("No order received email tasks available - waiting for next cycle")
            return
        
        logger.info(f"Found {len(tasks)} order received email task(s) to process")
        
        for task in tasks:
            _process_order_received_email_task(task, worker)
        
        logger.info("OrderReceivedEmailWorker: Cycle completed successfully")
        
    except Exception as e:
        logger.error(f"Error in OrderReceivedEmailWorker: {e}", exc_info=True)


def _process_order_received_email_task(task: Dict[str, Any], worker: CamundaExternalTaskWorker) -> None:
    """Process a single order received email task"""
    task_id = task.get("id")
    logger.info(f"Processing order received email task: {task_id}")
    
    try:
        variables = task.get("variables", {})
        logger.info(f"Task variables: {list(variables.keys())}")
        
        subscription_name = variables.get("subscriptionName", {}).get("value", "Unknown")
        responsible = variables.get("responsible", {}).get("value", "")
        responsible_email = variables.get("responsibleEmail", {}).get("value", "")
        
        logger.info(f"   Subscription: {subscription_name}")
        logger.info(f"   Responsible: {responsible} <{responsible_email}>")
        
        # Send the order received email
        _send_order_received_email_from_variables(variables)
        
        # Complete the task
        logger.info(f"Completing task {task_id}")
        worker.complete_task(task_id, {})
        logger.info(f"Order received email task {task_id} completed successfully")
        
    except Exception as e:
        error_msg = f"Failed to process order received email task: {str(e)}"
        logger.error(f"{error_msg}", exc_info=True)
        worker.fail_task(task_id, error_msg, retries=3)


# ============================================================================
# FUNCTION 5: Health - Health Check Endpoint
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
        camunda_error = None
        
        if config.CAMUNDA_URL:
            try:
                health_url = f"{config.CAMUNDA_URL}/engine/default/metrics"
                response = requests.get(health_url, timeout=config.HEALTH_CHECK_TIMEOUT)
                camunda_healthy = response.status_code == 200
            except Exception as e:
                logger.warning(f"Camunda health check failed: {e}")
                camunda_healthy = False
                camunda_error = str(e)
        
        health_data = {
            "status": "healthy" if camunda_healthy else "degraded",
            "timestamp": datetime.now().isoformat(),
            "version": "2.0.0",
            "checks": {
                "camunda": "healthy" if camunda_healthy else "unhealthy",
                "camunda_error": camunda_error,
                "camunda_url": config.CAMUNDA_URL,
                "function": "healthy",
                "simulation_mode": config.SIMULATION_MODE,
                "worker_topic": config.EXTERNAL_TASK_TOPIC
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
# FUNCTION 6: ProcessStatus - Get Process Instance Status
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
# FUNCTION 7: SendConfirmationEmail - Email Notification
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

# ============================================================================
# FUNCTION: Test SMTP - HTTP Trigger (for debugging email configuration)
# ============================================================================

@app.function_name(name="TestSMTP")
@app.route(route="test_smtp", methods=["GET", "POST"], auth_level=func.AuthLevel.ANONYMOUS)
def test_smtp_handler(req: func.HttpRequest) -> func.HttpResponse:
    """
    Test SMTP configuration and send a test email
    GET /test_smtp - Check SMTP configuration
    POST /test_smtp with {"email": "test@example.com"} - Send test email
    """
    try:
        # Check configuration
        smtp_config = {
            "SMTP_HOST": config.SMTP_HOST or "NOT SET",
            "SMTP_PORT": config.SMTP_PORT,
            "SMTP_USER": config.SMTP_USER or "NOT SET",
            "SMTP_PASS": "***" if config.SMTP_PASS else "NOT SET",
            "MAIL_FROM": config.MAIL_FROM or "NOT SET",
            "configured": bool(config.SMTP_HOST and config.SMTP_USER and config.SMTP_PASS and config.MAIL_FROM)
        }
        
        if req.method == "GET":
            return func.HttpResponse(
                json.dumps(smtp_config, indent=2),
                status_code=200,
                mimetype="application/json"
            )
        
        # POST: Send test email
        if not smtp_config["configured"]:
            return func.HttpResponse(
                json.dumps({"error": "SMTP not configured", "config": smtp_config}),
                status_code=400,
                mimetype="application/json"
            )
        
        data = req.get_json()
        test_email = data.get("email") if data else None
        
        if not test_email:
            return func.HttpResponse(
                json.dumps({"error": "Please provide 'email' in request body"}),
                status_code=400,
                mimetype="application/json"
            )
        
        # Send test email
        success = send_email_notification(
            smtp_host=config.SMTP_HOST,
            smtp_port=config.SMTP_PORT,
            smtp_user=config.SMTP_USER,
            smtp_pass=config.SMTP_PASS,
            mail_from=config.MAIL_FROM,
            to_emails=[test_email],
            subject="Azure Subscription System - Test Email",
            body="This is a test email from your Azure Subscription Order system. If you receive this, SMTP is configured correctly!",
            html_body="""
                <html>
                <body style="font-family: Arial, sans-serif; padding: 20px;">
                    <h2>SMTP Test Successful</h2>
                    <p>This is a test email from your <strong>Azure Subscription Order system</strong>.</p>
                    <p>If you receive this, your SMTP configuration is working correctly!</p>
                    <hr>
                    <p><small>Configuration: {}</small></p>
                </body>
                </html>
            """.format(f"{config.SMTP_HOST}:{config.SMTP_PORT}")
        )
        
        if success:
            return func.HttpResponse(
                json.dumps({
                    "success": True,
                    "message": f"Test email sent successfully to {test_email}",
                    "config": smtp_config
                }),
                status_code=200,
                mimetype="application/json"
            )
        else:
            return func.HttpResponse(
                json.dumps({
                    "success": False,
                    "message": "Failed to send test email - check application logs for details",
                    "config": smtp_config
                }),
                status_code=500,
                mimetype="application/json"
            )
    
    except Exception as e:
        logger.error(f"Error in test_smtp: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=500,
            mimetype="application/json"
        )


# ============================================================================
# FUNCTION 8: Test Order Received Email
# ============================================================================

@app.route(route="test_order_received_email", methods=["POST"], auth_level=func.AuthLevel.ANONYMOUS)
def test_order_received_email_handler(req: func.HttpRequest) -> func.HttpResponse:
    """
    Test the 'order received' email sending
    POST /test_order_received_email with test data
    """
    try:
        data = req.get_json() if req.method == "POST" else {}
        
        # Use provided data or test data
        if not data:
            data = {
                "subscriptionName": "Test Subscription",
                "firstResponsibleName": "Test User",
                "firstResponsibleEmail": "you@example.com",
                "secondResponsibleEmail": "",
                "orgunit": "IT-Services"
            }
        
        logger.info(f"Testing order received email with data: {data}")
        
        # Call the function directly
        _send_order_received_email(data)
        
        return func.HttpResponse(
            json.dumps({"success": True, "message": "Order received email test triggered"}),
            status_code=200,
            mimetype="application/json"
        )
        
    except Exception as e:
        logger.error(f"Error in test_order_received_email: {str(e)}", exc_info=True)
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=500,
            mimetype="application/json"
        )