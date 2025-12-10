import logging
import os
import json
import time
import requests
from typing import Dict, Any, Optional

# Camunda Configuration
CAMUNDA_URL = os.environ.get("CAMUNDA_URL", "http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest")
WORKER_ID = "azure-subscription-worker"
TOPIC_NAME = "create-azure-subscription"
LOCK_DURATION = 60000  # 60 seconds

# Azure Configuration (für später - simuliert erstmal)
AZURE_SUBSCRIPTION_API = "https://management.azure.com/providers/Microsoft.Subscription/aliases"
AZURE_API_VERSION = "2021-10-01"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CamundaExternalTaskWorker:
    """
    External Task Worker for Camunda.
    Polls Camunda for tasks and executes them.
    """
    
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
            "topics": [
                {
                    "topicName": topic,
                    "lockDuration": lock_duration,
                    "variables": [
                        "subscriptionName",
                        "workload",
                        "responsible",
                        "orgunit",
                        "cost_center"
                    ]
                }
            ]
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
            logger.info(f"✅ Task {task_id} completed successfully")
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
            "retryTimeout": 10000  # 10 seconds
        }
        
        try:
            response = requests.post(
                url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            response.raise_for_status()
            logger.warning(f"⚠️ Task {task_id} marked as failed: {error_message}")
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
    
    TODO: Implement real Azure API call with:
    - Service Principal Authentication
    - OAuth Token Management
    - Async Operation Polling
    
    For now: Simulated response
    """
    logger.info(f"📝 Creating Azure Subscription: {subscription_name} (Workload: {workload})")
    
    # SIMULATION - Replace with real Azure API call
    time.sleep(2)  # Simulate API call delay
    
    subscription_id = f"sub-{int(time.time())}"
    
    logger.info(f"✅ Subscription created: {subscription_id}")
    
    return {
        "subscriptionId": subscription_id,
        "subscriptionStatus": "Active",
        "message": f"Subscription '{subscription_name}' created successfully"
    }


def process_subscription_task(task: Dict[str, Any], worker: CamundaExternalTaskWorker):
    """Process a single subscription creation task."""
    task_id = task.get("id")
    logger.info(f"🔄 Processing task: {task_id}")
    
    try:
        # Extract variables
        variables = task.get("variables", {})
        subscription_name = variables.get("subscriptionName", {}).get("value", "Unknown")
        workload = variables.get("workload", {}).get("value", "DevTest")
        responsible = variables.get("responsible", {}).get("value", "")
        
        logger.info(f"   Subscription: {subscription_name}")
        logger.info(f"   Workload: {workload}")
        logger.info(f"   Responsible: {responsible}")
        
        # Create Azure Subscription
        result = create_azure_subscription(subscription_name, workload)
        
        # Complete task with result variables
        worker.complete_task(task_id, result)
        
    except Exception as e:
        error_msg = f"Failed to create subscription: {str(e)}"
        logger.error(f"❌ {error_msg}")
        worker.fail_task(task_id, error_msg, retries=3)


def main(mytimer) -> None:
    """
    Azure Function Timer Trigger.
    Runs every 30 seconds to poll Camunda for tasks.
    """
    logger.info("⏰ External Task Worker triggered")
    
    # Initialize worker
    worker = CamundaExternalTaskWorker(CAMUNDA_URL, WORKER_ID)
    
    # Fetch tasks
    tasks = worker.fetch_and_lock(TOPIC_NAME, LOCK_DURATION)
    
    if not tasks:
        logger.info("✨ No tasks available")
        return
    
    logger.info(f"📦 Found {len(tasks)} task(s)")
    
    # Process each task
    for task in tasks:
        process_subscription_task(task, worker)
    
    logger.info("🏁 Worker cycle completed")


# For local testing
if __name__ == "__main__":
    class MockTimer:
        pass
    
    logger.info("🧪 Running in local test mode...")
    main(MockTimer())
