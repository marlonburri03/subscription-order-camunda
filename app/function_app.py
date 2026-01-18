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


# Global Configuration and Logger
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



# Subscription Worker function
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
        
        logger.info(f"✓ Found {len(tasks)} task(s) to process")
        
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
            
            # Send confirmation email after successful subscription creation
            _send_confirmation_email_after_task(variables)
        else:
            error_msg = result.get("error", "Unknown error")
            logger.error(f"Subscription creation failed: {error_msg}")
            worker.fail_task(task_id, error_msg, retries=3)
        
    except Exception as e:
        error_msg = f"Failed to process task: {str(e)}"
        logger.error(f"Failed to process task: {error_msg}", exc_info=True)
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
            "secondResponsibleEmail": second_responsible_email,
            "orgunit": orgunit,
            "projectName": subscription_name,  # Use subscription name as project name
            "environments": environments,
            "cost_center": cost_center
        }
        
        subject = f"[CONFIRMATION] Azure Subscription Order: {subscription_name}"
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
            logger.info(f"Order received email sent from Worker successfully")
        else:
            logger.warning(f"Failed to send order received email from Worker")
            
    except Exception as e:
        logger.error(f"Error sending order received email from Worker: {e}", exc_info=True)

# Order Received Email Worker function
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
        
        logger.info(f"✓ Found {len(tasks)} order received email task(s) to process")
        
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

# Health Check function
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