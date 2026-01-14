"""
Camunda External Task Worker Service
Handles communication with Camunda Engine
"""
import logging
import requests
from typing import Dict, Any, List

logger = logging.getLogger(__name__)


class CamundaExternalTaskWorker:
    """External Task Worker for Camunda"""
    
    def __init__(self, base_url: str, worker_id: str, timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.worker_id = worker_id
        self.timeout = timeout
        self.fetch_url = f"{self.base_url}/external-task/fetchAndLock"
        self.complete_url_template = f"{self.base_url}/external-task/{{task_id}}/complete"
        self.failure_url_template = f"{self.base_url}/external-task/{{task_id}}/failure"
        
    def fetch_and_lock(self, topic: str, lock_duration: int, max_tasks: int = 10) -> List[Dict[str, Any]]:
        """Fetch and lock external tasks from Camunda"""
        payload = {
            "workerId": self.worker_id,
            "maxTasks": max_tasks,
            "usePriority": True,
            "topics": [{
                "topicName": topic,
                "lockDuration": lock_duration,
                "variables": [
                    "subscriptionName",
                    "subscriptionType",
                    "environments",
                    "responsible",
                    "responsibleEmail",
                    "secondResponsible",
                    "secondResponsibleEmail",
                    "orgunit",
                    "cost_center",
                    "projectName"
                ]
            }]
        }
        
        try:
            response = requests.post(
                self.fetch_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching tasks: {e}")
            return []
    
    def complete_task(self, task_id: str, variables: Dict[str, Any]) -> bool:
        """Complete an external task"""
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
                timeout=self.timeout
            )
            response.raise_for_status()
            logger.info(f"Task {task_id} completed successfully")
            return True
        except Exception as e:
            logger.error(f"Error completing task {task_id}: {e}")
            return False
    
    def fail_task(self, task_id: str, error_message: str, retries: int = 3) -> bool:
        """Report task failure to Camunda with exponential backoff"""
        url = self.failure_url_template.format(task_id=task_id)
        
        # Calculate retry timeout with exponential backoff
        base_timeout = 10000  # 10 seconds
        retry_timeout = base_timeout * (2 ** (3 - retries)) if retries > 0 else base_timeout
        
        payload = {
            "workerId": self.worker_id,
            "errorMessage": error_message,
            "retries": retries,
            "retryTimeout": int(retry_timeout)
        }
        
        try:
            response = requests.post(
                url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=self.timeout
            )
            response.raise_for_status()
            logger.warning(
                f"Task {task_id} marked as failed (retries={retries}, timeout={retry_timeout}ms): {error_message}"
            )
            return True
        except Exception as e:
            logger.error(f"Error failing task {task_id}: {e}")
            return False
    
    @staticmethod
    def _format_variables(variables: Dict[str, Any]) -> Dict[str, Dict]:
        """Format variables for Camunda"""
        formatted = {}
        for key, value in variables.items():
            # Important: bool is subclass of int in Python; check bool first
            if isinstance(value, bool):
                var_type = "Boolean"
            elif isinstance(value, int):
                var_type = "Integer"
            elif isinstance(value, str):
                var_type = "String"
            else:
                var_type = "String"
            formatted[key] = {
                "value": value,
                "type": var_type
            }
        return formatted
