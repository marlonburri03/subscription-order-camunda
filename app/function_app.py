"""
Azure Functions v2 - Main Entry Point
All functions defined in this single file for simplicity
"""
import azure.functions as func
import json
import logging
import requests
import os
import time
from typing import Dict, Any

# Create the main FunctionApp instance
app = func.FunctionApp()

# =============================================================================
# FUNCTION 1: start_process - HTTP Trigger
# =============================================================================

@app.function_name(name="StartProcess")
@app.route(route="start_process", methods=["POST", "OPTIONS"], auth_level=func.AuthLevel.ANONYMOUS)
def start_process_handler(req: func.HttpRequest) -> func.HttpResponse:
    """Public API endpoint to start Camunda process from frontend"""
    
    # Handle CORS preflight
    if req.method == "OPTIONS":
        return func.HttpResponse(status_code=200, headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        })
    
    logging.info('Start process function triggered - acting as CORS proxy to Camunda.')
    
    camunda_url = os.environ.get(
        'CAMUNDA_URL',
        'http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest'
    )
    start_process_url = f"{camunda_url}/process-definition/key/SubscriptionOrderProcess_Final/start"
    
    try:
        data = req.get_json()
        
        camunda_payload = {
            "variables": {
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
        
        logging.info(f"Forwarding request to Camunda: {start_process_url}")
        
        response = requests.post(
            start_process_url,
            json=camunda_payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.ok:
            result = response.json()
            logging.info(f"Process started successfully: {result.get('id', 'N/A')}")
            
            return func.HttpResponse(
                json.dumps({"processInstanceId": result.get("id", "N/A"), "success": True}),
                status_code=200,
                mimetype="application/json"
            )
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
        logging.error(f"Error in start_process function: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": str(e), "success": False}),
            status_code=500,
            mimetype="application/json"
        )


# =============================================================================
# FUNCTION 2: subscription_worker - Timer Trigger (External Task Worker)
# =============================================================================

# Camunda Configuration
CAMUNDA_URL = os.environ.get("CAMUNDA_URL", "http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest")
WORKER_ID = "azure-subscription-worker"
TOPIC_NAME = "create-azure-subscription"
LOCK_DURATION = 60000  # 60 seconds

logger = logging.getLogger(__name__)


class CamundaExternalTaskWorker:
    """External Task Worker for Camunda"""
    
    def __init__(self, base_url: str, worker_id: str):
        self.base_url = base_url.rstrip('/')
        self.worker_id = worker_id
        self.fetch_url = f"{self.base_url}/external-task/fetchAndLock"
        self.complete_url_template = f"{self.base_url}/external-task/{{task_id}}/complete"
        self.failure_url_template = f"{self.base_url}/external-task/{{task_id}}/failure"
        
    def fetch_and_lock(self, topic: str, lock_duration: int) -> list:
        """Fetch and lock external tasks from Camunda."""
        payload = {
            "workerId": self.worker_id,
            "maxTasks": 10,
            "usePriority": True,
            "topics": [{
                "topicName": topic,
                "lockDuration": lock_duration,
                "variables": ["subscriptionName", "workload", "responsible", "orgunit", "cost_center"]
            }]
        }
        
        try:
            response = requests.post(
                self.fetch_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching tasks: {e}")
            return []
    
    def complete_task(self, task_id: str, variables: Dict[str, Any]):
        """Complete an external task."""
        url = self.complete_url_template.format(task_id=task_id)
        payload = {
            "workerId": self.worker_id,
            "variables": self._format_variables(variables)
        }
        
        try:
            response = requests.post(
                url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            response.raise_for_status()
            logger.info(f"Task {task_id} completed successfully")
        except Exception as e:
            logger.error(f"Error completing task {task_id}: {e}")
            raise
    
    def fail_task(self, task_id: str, error_message: str, retries: int = 3):
        """Report task failure to Camunda."""
        url = self.failure_url_template.format(task_id=task_id)
        payload = {
            "workerId": self.worker_id,
            "errorMessage": error_message,
            "retries": retries,
            "retryTimeout": 10000
        }
        
        try:
            response = requests.post(
                url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            response.raise_for_status()
            logger.warning(f"Task {task_id} marked as failed: {error_message}")
        except Exception as e:
            logger.error(f"Error failing task {task_id}: {e}")
    
    def _format_variables(self, variables: Dict[str, Any]) -> Dict[str, Dict]:
        """Format variables for Camunda."""
        formatted = {}
        for key, value in variables.items():
            formatted[key] = {
                "value": value,
                "type": "String" if isinstance(value, str) else "Integer" if isinstance(value, int) else "Boolean"
            }
        return formatted


def create_azure_subscription(subscription_name: str, workload: str) -> Dict[str, str]:
    """
    Create Azure Subscription via Management API.
    TODO: Implement real Azure API call - currently simulated
    """
    logger.info(f"Creating Azure Subscription: {subscription_name} (Workload: {workload})")
    
    # SIMULATION - Replace with real Azure API call
    time.sleep(2)
    subscription_id = f"sub-{int(time.time())}"
    
    logger.info(f"Subscription created: {subscription_id}")
    
    return {
        "subscriptionId": subscription_id,
        "subscriptionStatus": "Active",
        "message": f"Subscription '{subscription_name}' created successfully"
    }


def process_subscription_task(task: Dict[str, Any], worker: CamundaExternalTaskWorker):
    """Process a single subscription creation task."""
    task_id = task.get("id")
    logger.info(f"Processing task: {task_id}")
    
    try:
        variables = task.get("variables", {})
        subscription_name = variables.get("subscriptionName", {}).get("value", "Unknown")
        workload = variables.get("workload", {}).get("value", "DevTest")
        responsible = variables.get("responsible", {}).get("value", "")
        
        logger.info(f"   Subscription: {subscription_name}")
        logger.info(f"   Workload: {workload}")
        logger.info(f"   Responsible: {responsible}")
        
        result = create_azure_subscription(subscription_name, workload)
        worker.complete_task(task_id, result)
        
    except Exception as e:
        error_msg = f"Failed to create subscription: {str(e)}"
        logger.error(error_msg)
        worker.fail_task(task_id, error_msg, retries=3)


@app.function_name(name="SubscriptionWorker")
@app.timer_trigger(schedule="*/30 * * * * *", arg_name="mytimer", run_on_startup=False)
def subscription_worker_handler(mytimer: func.TimerRequest) -> None:
    """
    External Task Worker - Polls Camunda every 30 seconds
    """
    logger.info("External Task Worker triggered")
    
    worker = CamundaExternalTaskWorker(CAMUNDA_URL, WORKER_ID)
    tasks = worker.fetch_and_lock(TOPIC_NAME, LOCK_DURATION)
    
    if not tasks:
        logger.info("No tasks available")
        return
    
    logger.info(f"Found {len(tasks)} task(s)")
    
    for task in tasks:
        process_subscription_task(task, worker)
    
    logger.info("Worker cycle completed")
