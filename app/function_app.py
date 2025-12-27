"""
Azure Functions v2 - Main Entry Point
All functions and services in this single file for production deployment compatibility
This single-file approach ensures all dependencies are available in the Azure Functions runtime
"""
import azure.functions as func
import json
import logging
import requests
import os
import time
import hashlib
import uuid
import re
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import smtplib
from email.message import EmailMessage
from functools import wraps
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from azure.identity import ClientSecretCredential, DefaultAzureCredential

# ============================================================================
# INPUT VALIDATOR - INLINE
# ============================================================================

class ValidationError(Exception):
    """Custom exception für Validierungsfehler"""
    pass


class SubscriptionInputValidator:
    """Validiert Subscription Order Request Daten"""
    
    REQUIRED_FIELDS = [
        'subscriptionName',
        'responsible',
        'responsibleEmail',
        'orgunit',
        'cost_center',
        'subscriptionType',
        'workload',
        'environments',
        'termsAgreed'
    ]
    
    VALID_SUBSCRIPTION_TYPES = [
        'devtest',
        'production',
        'training',
        'poc'
    ]
    
    VALID_WORKLOADS = [
        'web',
        'database',
        'ai-ml',
        'iot',
        'analytics',
        'development'
    ]
    
    VALID_ENVIRONMENTS = [
        'dev',
        'test',
        'staging',
        'production'
    ]
    
    @staticmethod
    def validate_order_request(data: Dict[str, Any]) -> List[str]:
        """Validiere einen Subscription Order Request"""
        errors = []
        
        if not isinstance(data, dict):
            return ["Request body muss ein JSON object sein"]
        
        for field in SubscriptionInputValidator.REQUIRED_FIELDS:
            if field not in data:
                errors.append(f"Erforderliches Feld fehlt: {field}")
            elif data[field] is None or data[field] == "":
                errors.append(f"Feld '{field}' darf nicht leer sein")
        
        if errors:
            return errors
        
        if not SubscriptionInputValidator._is_valid_email(data.get('responsibleEmail', '')):
            errors.append("Ungültiges Email-Format")
        
        sub_type = data.get('subscriptionType', '').lower()
        if sub_type not in SubscriptionInputValidator.VALID_SUBSCRIPTION_TYPES:
            errors.append(f"Ungültiger subscriptionType: {sub_type}")
        
        workload = data.get('workload', '').lower()
        if workload not in SubscriptionInputValidator.VALID_WORKLOADS:
            errors.append(f"Ungültiger workload: {workload}")
        
        environments_str = data.get('environments', '')
        if environments_str:
            env_list = [e.strip().lower() for e in environments_str.split(',')]
            invalid_envs = [e for e in env_list if e not in SubscriptionInputValidator.VALID_ENVIRONMENTS]
            if invalid_envs:
                errors.append(f"Ungültige environments: {', '.join(invalid_envs)}")
        
        if not data.get('termsAgreed', False):
            errors.append("Bedingungen müssen akzeptiert werden")
        
        if len(data.get('responsible', '')) > 100:
            errors.append("Name 'responsible' darf max. 100 Zeichen sein")
        
        if len(data.get('cost_center', '')) > 50:
            errors.append("'cost_center' darf max. 50 Zeichen sein")
        
        return errors
    
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        """Prüfe ob Email-Adresse gültig ist"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None


# ============================================================================
# AZURE SUBSCRIPTION SERVICE - INLINE
# ============================================================================

class AzureSubscriptionService:
    """Service for creating Azure Subscriptions via Management API"""
    
    MANAGEMENT_API_VERSION = "2021-10-01"
    BASE_URL = "https://management.azure.com"
    
    def __init__(self, simulation_mode: bool = False):
        self.simulation_mode = simulation_mode
        self.credential = None
        self.access_token = None
        
        self.billing_account = os.environ.get("AZURE_BILLING_ACCOUNT")
        self.billing_profile = os.environ.get("AZURE_BILLING_PROFILE")
        self.invoice_section = os.environ.get("AZURE_INVOICE_SECTION")
        self.management_group_id = os.environ.get("AZURE_MANAGEMENT_GROUP_ID", "/providers/Microsoft.Management/managementGroups/mg-root")
        
        if not self.simulation_mode:
            self._initialize_credentials()
    
    def _initialize_credentials(self):
        """Initialize Azure credentials"""
        try:
            client_id = os.environ.get("AZURE_CLIENT_ID")
            client_secret = os.environ.get("AZURE_CLIENT_SECRET")
            tenant_id = os.environ.get("AZURE_TENANT_ID")
            
            if client_id and client_secret and tenant_id:
                logging.info("Authenticating with Service Principal")
                self.credential = ClientSecretCredential(
                    tenant_id=tenant_id,
                    client_id=client_id,
                    client_secret=client_secret
                )
            else:
                logging.info("Authenticating with DefaultAzureCredential")
                self.credential = DefaultAzureCredential()
            
            self.access_token = self.credential.get_token(
                "https://management.azure.com/.default"
            ).token
            logging.info("Azure authentication successful")
        except Exception as e:
            logging.error(f"Failed to authenticate with Azure: {e}")
            raise
    
    def create_subscription(
        self,
        subscription_name: str,
        workload: str,
        responsible: str,
        responsible_email: str,
        orgunit: str,
        cost_center: str,
        max_retries: int = 5,
        retry_delay: int = 10
    ) -> Dict[str, Any]:
        """Create Azure Subscription with governance tags"""
        if self.simulation_mode:
            return self._create_simulated_subscription(
                subscription_name, workload, responsible, orgunit, cost_center
            )
        
        try:
            logging.info(f"Creating Azure Subscription: {subscription_name}")
            
            alias_name = self._generate_alias_name(subscription_name)
            subscription_id = self._create_subscription_alias(
                alias_name, subscription_name, workload
            )
            
            subscription_details = self._wait_for_provisioning(
                subscription_id, max_retries, retry_delay
            )
            
            self._apply_governance_tags(
                subscription_id,
                responsible,
                responsible_email,
                orgunit,
                cost_center,
                workload
            )
            
            logging.info(f"Subscription created successfully: {subscription_id}")
            
            return {
                "success": True,
                "subscription_id": subscription_id,
                "subscription_name": subscription_name,
                "alias_name": alias_name,
                "state": "Succeeded",
                "message": f"Subscription '{subscription_name}' created successfully",
                "simulation_mode": False,
                "details": subscription_details
            }
        except Exception as e:
            logging.error(f"Failed to create subscription: {e}")
            return {
                "success": False,
                "error": str(e),
                "subscription_name": subscription_name,
                "simulation_mode": False
            }
    
    def _create_subscription_alias(
        self, alias_name: str, subscription_name: str, workload: str
    ) -> str:
        """Create subscription alias via Azure Management API"""
        url = f"{self.BASE_URL}/providers/Microsoft.Subscription/aliases/{alias_name}?api-version={self.MANAGEMENT_API_VERSION}"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "properties": {
                "displayName": subscription_name,
                "workload": workload,
                "billingScope": f"/providers/Microsoft.Billing/billingAccounts/{self.billing_account}/billingProfiles/{self.billing_profile}/invoiceSections/{self.invoice_section}",
                "managementGroupId": self.management_group_id
            }
        }
        
        logging.info(f"Sending PUT request to create subscription alias: {alias_name}")
        
        response = requests.put(url, json=payload, headers=headers, timeout=30)
        
        if response.status_code in [200, 201]:
            result = response.json()
            subscription_id = result.get("properties", {}).get("subscriptionId")
            logging.info(f"Subscription alias created: {subscription_id}")
            return subscription_id
        else:
            error_msg = f"Failed to create subscription alias: {response.status_code} - {response.text}"
            logging.error(error_msg)
            raise Exception(error_msg)
    
    def _wait_for_provisioning(
        self, subscription_id: str, max_retries: int, retry_delay: int
    ) -> Dict[str, Any]:
        """Poll subscription provisioning status with exponential backoff"""
        url = f"{self.BASE_URL}/subscriptions/{subscription_id}?api-version={self.MANAGEMENT_API_VERSION}"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}"
        }
        
        for attempt in range(max_retries):
            logging.info(f"Polling subscription status (attempt {attempt + 1}/{max_retries})")
            
            response = requests.get(url, headers=headers, timeout=30)
            
            if response.ok:
                data = response.json()
                state = data.get("state", "Unknown")
                logging.info(f"Subscription state: {state}")
                
                if state == "Enabled":
                    logging.info("Subscription provisioning completed")
                    return data
                elif state in ["Deleted", "Failed"]:
                    raise Exception(f"Subscription provisioning failed: {state}")
            
            wait_time = retry_delay * (2 ** attempt)
            logging.info(f"Waiting {wait_time}s before next poll...")
            time.sleep(wait_time)
        
        raise Exception(f"Subscription provisioning timed out")
    
    def _apply_governance_tags(
        self,
        subscription_id: str,
        responsible: str,
        responsible_email: str,
        orgunit: str,
        cost_center: str,
        workload: str
    ):
        """Apply governance tags to subscription"""
        url = f"{self.BASE_URL}/subscriptions/{subscription_id}/providers/Microsoft.Resources/tags/default?api-version=2021-04-01"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        tags = {
            "properties": {
                "tags": {
                    "Responsible": responsible,
                    "ResponsibleEmail": responsible_email,
                    "OrgUnit": orgunit,
                    "CostCenter": cost_center,
                    "Workload": workload,
                    "CreatedBy": "Camunda-Automation",
                    "CreatedDate": datetime.utcnow().isoformat()
                }
            }
        }
        
        logging.info(f"Applying governance tags to subscription {subscription_id}")
        response = requests.put(url, json=tags, headers=headers, timeout=30)
        
        if response.ok:
            logging.info("Governance tags applied successfully")
        else:
            logging.warning(f"Failed to apply tags: {response.status_code}")
    
    def _generate_alias_name(self, subscription_name: str) -> str:
        """Generate unique alias name"""
        clean_name = ''.join(c if c.isalnum() or c == '-' else '-' for c in subscription_name)
        timestamp = int(time.time())
        return f"alias-{clean_name[:40]}-{timestamp}"
    
    def _create_simulated_subscription(
        self,
        subscription_name: str,
        workload: str,
        responsible: str,
        orgunit: str,
        cost_center: str
    ) -> Dict[str, Any]:
        """Create simulated subscription for testing"""
        logging.info(f"[SIMULATION] Creating subscription: {subscription_name}")
        time.sleep(2)
        
        subscription_id = f"sub-sim-{int(time.time())}"
        
        return {
            "success": True,
            "subscription_id": subscription_id,
            "subscription_name": subscription_name,
            "alias_name": f"alias-{subscription_name.lower()}",
            "state": "Succeeded",
            "message": f"[SIMULATION] Subscription '{subscription_name}' created",
            "simulation_mode": True,
            "details": {
                "id": f"/subscriptions/{subscription_id}",
                "subscriptionId": subscription_id,
                "displayName": subscription_name,
                "state": "Enabled",
                "tags": {
                    "Responsible": responsible,
                    "OrgUnit": orgunit,
                    "CostCenter": cost_center,
                    "Workload": workload,
                    "CreatedBy": "Camunda-Automation"
                }
            }
        }

# Create the main FunctionApp instance
app = func.FunctionApp()
logger = logging.getLogger(__name__)

# Idempotency cache (In production: use Azure Table Storage)
_idempotency_cache = {}

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def create_session_with_retry(max_retries=3):
    """Create requests session with automatic retry logic"""
    session = requests.Session()
    retry_strategy = Retry(
        total=max_retries,
        backoff_factor=1,  # 1s, 2s, 4s
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["POST", "GET", "PUT", "DELETE"]
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

def _generate_idempotency_key(data: Dict) -> str:
    """Generate idempotency key from request data"""
    key_string = f"{data.get('responsible')}:{data.get('responsibleEmail')}:{datetime.now().strftime('%Y-%m-%d')}"
    return hashlib.sha256(key_string.encode()).hexdigest()

def _cache_get(key: str) -> Any:
    """Get cached response"""
    if key in _idempotency_cache:
        cached = _idempotency_cache[key]
        if datetime.now() < cached["expires_at"]:
            logger.info(f"Returning cached response for key: {key}")
            return cached["response"]
        else:
            del _idempotency_cache[key]
    return None

def _cache_set(key: str, response: Any, ttl_seconds: int = 3600):
    """Cache response with TTL"""
    _idempotency_cache[key] = {
        "response": response,
        "expires_at": datetime.now() + timedelta(seconds=ttl_seconds)
    }

# =============================================================================
# FUNCTION 1: start_process - HTTP Trigger (WITH RETRY & IDEMPOTENCY)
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
        
        # Check idempotency cache
        idempotency_key = _generate_idempotency_key(data)
        cached_response = _cache_get(idempotency_key)
        if cached_response:
            return cached_response
        
        # Validate input data
        try:
            validation_errors = SubscriptionInputValidator.validate_order_request(data)
            if validation_errors:
                logging.warning(f"Validation errors: {validation_errors}")
                error_response = func.HttpResponse(
                    json.dumps({
                        "success": False,
                        "error": "Validation failed",
                        "validationErrors": validation_errors
                    }),
                    status_code=400,
                    mimetype="application/json"
                )
                return error_response
        except Exception as ve:
            logging.error(f"Validation error: {str(ve)}")
            return func.HttpResponse(
                json.dumps({
                    "success": False,
                    "error": f"Validation error: {str(ve)}"
                }),
                status_code=400,
                mimetype="application/json"
            )
        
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
        
        logging.info(f"Forwarding request to Camunda: {start_process_url}")
        
        # Use session with retry logic
        session = create_session_with_retry(max_retries=3)
        response = session.post(
            start_process_url,
            json=camunda_payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.ok:
            result = response.json()
            logging.info(f"Process started successfully: {result.get('id', 'N/A')}")
            
            success_response = func.HttpResponse(
                json.dumps({"processInstanceId": result.get("id", "N/A"), "success": True}),
                status_code=200,
                mimetype="application/json"
            )
            # Cache successful response
            _cache_set(idempotency_key, success_response)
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
                "variables": ["subscriptionName", "workload", "responsible", "responsibleEmail", "orgunit", "cost_center"]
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
            if not response.ok:
                logger.error(f"Complete failed (status={response.status_code}): {response.text}")
                response.raise_for_status()
            logger.info(f"Task {task_id} completed successfully")
        except Exception as e:
            logger.error(f"Error completing task {task_id}: {e}")
            raise
    
    def fail_task(self, task_id: str, error_message: str, retries: int = 3):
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
                timeout=10
            )
            response.raise_for_status()
            logger.warning(
                f"Task {task_id} marked as failed (retries={retries}, timeout={retry_timeout}ms): {error_message}"
            )
        except Exception as e:
            logger.error(f"Error failing task {task_id}: {e}")
    
    def _format_variables(self, variables: Dict[str, Any]) -> Dict[str, Dict]:
        """Format variables for Camunda."""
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


def send_email_notification(to_email: str, subject: str, body: str) -> bool:
    """Send an email via SMTP using environment configuration.
    Required env vars: SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, MAIL_FROM
    Returns True if sent, else False.
    """
    try:
        smtp_host = os.environ.get("SMTP_HOST")
        smtp_port = int(os.environ.get("SMTP_PORT", "587"))
        smtp_user = os.environ.get("SMTP_USER")
        smtp_pass = os.environ.get("SMTP_PASS")
        mail_from = os.environ.get("MAIL_FROM", smtp_user)

        if not (smtp_host and smtp_user and smtp_pass and mail_from):
            logger.warning("SMTP not configured (missing env vars), skipping email notification")
            return False

        msg = EmailMessage()
        msg["From"] = mail_from
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)

        logger.info(f"Notification email sent to {to_email}")
        return True
    except Exception as e:
        logger.error(f"Failed to send email to {to_email}: {e}")
        return False


def create_azure_subscription(subscription_name: str, workload: str) -> Dict[str, str]:
    """
    Create Azure Subscription via Management API using AzureSubscriptionService
    """
    logger.info(f"Creating Azure Subscription: {subscription_name} (Workload: {workload})")
    
    # Check if simulation mode is enabled
    simulation_mode = os.environ.get("SIMULATION_MODE", "false").lower() == "true"
    
    # Initialize Azure Subscription Service
    service = AzureSubscriptionService(simulation_mode=simulation_mode)
    
    # Get additional parameters from environment or use defaults
    # In production, these should come from the process variables
    responsible = os.environ.get("DEFAULT_RESPONSIBLE", "Admin")
    responsible_email = os.environ.get("DEFAULT_RESPONSIBLE_EMAIL", "admin@example.com")
    orgunit = os.environ.get("DEFAULT_ORGUNIT", "IT")
    cost_center = os.environ.get("DEFAULT_COST_CENTER", "1000")
    
    # Create subscription with governance tags
    result = service.create_subscription(
        subscription_name=subscription_name,
        workload=workload,
        responsible=responsible,
        responsible_email=responsible_email,
        orgunit=orgunit,
        cost_center=cost_center
    )
    
    if result.get("success"):
        logger.info(f"Subscription created successfully: {result.get('subscription_id')}")
    else:
        logger.error(f"Subscription creation failed: {result.get('error')}")
    
    return result


def process_subscription_task(task: Dict[str, Any], worker: CamundaExternalTaskWorker):
    """Process a single subscription creation task."""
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
        logger.info(f"   OrgUnit: {orgunit}")
        logger.info(f"   Cost Center: {cost_center}")
        
        # Check if simulation mode is enabled
        simulation_mode = os.environ.get("SIMULATION_MODE", "false").lower() == "true"
        
        # Initialize Azure Subscription Service
        service = AzureSubscriptionService(simulation_mode=simulation_mode)
        
        # Create subscription with all governance parameters
        result = service.create_subscription(
            subscription_name=subscription_name,
            workload=workload,
            responsible=responsible,
            responsible_email=responsible_email,
            orgunit=orgunit,
            cost_center=cost_center
        )
        
        if result.get("success"):
            # Return only serializable data to Camunda
            camunda_result = {
                "subscriptionId": result.get("subscription_id"),
                "subscriptionStatus": "Active",
                "message": result.get("message"),
                "simulationMode": str(result.get("simulation_mode"))
            }
            worker.complete_task(task_id, camunda_result)
        else:
            error_msg = result.get("error", "Unknown error")
            logger.error(f"Subscription creation failed: {error_msg}")
            worker.fail_task(task_id, error_msg, retries=3)
        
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


# =============================================================================
# FUNCTION 3: health - Health Check Endpoint
# =============================================================================

@app.function_name(name="Health")
@app.route(route="health", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    """Health check endpoint for liveness probe"""
    try:
        # Check if we can connect to Camunda
        camunda_url = os.environ.get('CAMUNDA_URL', '')
        camunda_healthy = False
        
        if camunda_url:
            try:
                health_url = f"{camunda_url}/engine/default/metrics"
                response = requests.get(health_url, timeout=5)
                camunda_healthy = response.status_code == 200
            except Exception as e:
                logger.warning(f"Camunda health check failed: {e}")
                camunda_healthy = False
        
        # Build response
        health_data = {
            "status": "healthy" if camunda_healthy else "degraded",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
            "checks": {
                "camunda": "healthy" if camunda_healthy else "unhealthy",
                "function": "healthy",
                "simulation_mode": os.environ.get("SIMULATION_MODE", "false").lower() == "true"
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


# =============================================================================
# FUNCTION 4: process-status - Get Process Status
# =============================================================================

@app.function_name(name="ProcessStatus")
@app.route(route="process-status/{processInstanceId}", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def get_process_status(req: func.HttpRequest) -> func.HttpResponse:
    """Get status of a Camunda process instance"""
    try:
        process_instance_id = req.route_params.get("processInstanceId")
        
        if not process_instance_id:
            return func.HttpResponse(
                json.dumps({"error": "Missing processInstanceId"}),
                status_code=400,
                mimetype="application/json"
            )
        
        camunda_url = os.environ.get(
            'CAMUNDA_URL',
            'http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest'
        )
        
        # Query process instance from Camunda
        status_url = f"{camunda_url}/process-instance/{process_instance_id}"
        
        session = create_session_with_retry(max_retries=2)
        response = session.get(
            status_url,
            headers={'Content-Type': 'application/json'},
            timeout=10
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


# =============================================================================
# STANDALONE EXTERNAL TASK WORKER ENTRY POINT
# =============================================================================

def run_worker():
    """Run the External Task Worker in standalone mode"""
    logger.info("Starting Camunda External Task Worker (Standalone Mode)")
    logger.info(f"Camunda URL: {CAMUNDA_URL}")
    logger.info(f"Topic: {TOPIC_NAME}")
    logger.info(f"Worker ID: {WORKER_ID}")
    
    worker = CamundaExternalTaskWorker(CAMUNDA_URL, WORKER_ID)
    poll_interval = 5  # Poll every 5 seconds
    
    try:
        while True:
            try:
                # Fetch and lock tasks
                tasks = worker.fetch_and_lock(TOPIC_NAME, LOCK_DURATION)
                
                if tasks:
                    logger.info(f"Fetched {len(tasks)} tasks")
                    for task in tasks:
                        try:
                            # Extract task variables
                            task_vars = task.get("variables", {})
                            
                            # Process the subscription order
                            logger.info(f"Processing task {task['id']} for subscription: {task_vars.get('subscriptionName', 'Unknown')}")
                            
                            # In simulation mode, just mark as successful
                            if os.environ.get("SIMULATION_MODE", "false").lower() == "true":
                                logger.info(f"SIMULATION MODE: Would create subscription {task_vars.get('subscriptionName')}")
                                process_variables = {
                                    "subscriptionCreated": True,
                                    "subscriptionId": f"sub-{uuid.uuid4().hex[:8]}",
                                    "createdAt": datetime.now().isoformat()
                                }
                            else:
                                # Real Azure subscription creation would go here
                                process_variables = {
                                    "subscriptionCreated": True,
                                    "subscriptionId": f"sub-real-{uuid.uuid4().hex[:8]}",
                                    "createdAt": datetime.now().isoformat()
                                }
                            
                            worker.complete_task(task["id"], process_variables)
                            logger.info(f"Successfully completed task {task['id']}")

                            # Notify requester if email is available
                            requester_email = None
                            requester_name = None
                            # External Task variables use Camunda typed JSON ({type, value})
                            logger.info(f"DEBUG: task_vars = {task_vars}")
                            if isinstance(task_vars.get("responsibleEmail"), dict):
                                requester_email = task_vars["responsibleEmail"].get("value")
                                logger.info(f"DEBUG: Found requester_email = {requester_email}")
                            if isinstance(task_vars.get("responsible"), dict):
                                requester_name = task_vars["responsible"].get("value")
                                logger.info(f"DEBUG: Found requester_name = {requester_name}")

                            if requester_email:
                                subscription_name = task_vars.get('subscriptionName', {}).get('value', '')
                                mail_subject = f"Azure Subscription erstellt: {subscription_name}"
                                # Format timestamp to Swiss time (Europe/Zurich) - only date without time
                                created_at_raw = process_variables.get('createdAt', '')
                                try:
                                    created_dt = datetime.fromisoformat(created_at_raw)
                                    # Convert to Swiss timezone
                                    swiss_tz = ZoneInfo('Europe/Zurich')
                                    created_dt_swiss = created_dt.replace(tzinfo=ZoneInfo('UTC')).astimezone(swiss_tz)
                                    created_at_formatted = created_dt_swiss.strftime('%Y-%m-%d')
                                except:
                                    created_at_formatted = created_at_raw
                                
                                mail_body = (
                                    f"Hallo {requester_name or ''},\n\n"
                                    f"Ihre Bestellung wurde erfolgreich verarbeitet.\n\n"
                                    f"Subscription-Name: {subscription_name}\n"
                                    f"Subscription-ID: {process_variables.get('subscriptionId')}\n"
                                    f"Erstellt am: {created_at_formatted}\n\n"
                                    f"Freundliche Grüsse\nCamunda Automation"
                                )
                                logger.info(f"DEBUG: Sending email to {requester_email} with subject: {mail_subject}")
                                send_email_notification(requester_email, mail_subject, mail_body)
                            else:
                                logger.warning(f"DEBUG: No requester_email found in task_vars")
                        except Exception as task_error:
                            logger.error(f"Error processing task {task['id']}: {task_error}")
                            worker.fail_task(
                                task["id"],
                                str(task_error),
                                retries=2
                            )
                else:
                    logger.debug(f"No tasks available, waiting {poll_interval} seconds...")
                
                time.sleep(poll_interval)
                
            except Exception as poll_error:
                logger.error(f"Error in poll loop: {poll_error}")
                time.sleep(poll_interval)
                
    except KeyboardInterrupt:
        logger.info("Worker shutting down (Ctrl+C)")
    except Exception as e:
        logger.error(f"Fatal error in worker: {e}")
        raise


# =============================================================================
# FUNCTION: send_confirmation_email - HTTP Trigger
# =============================================================================

@app.function_name(name="SendConfirmationEmail")
@app.route(route="send-confirmation-email", methods=["POST", "OPTIONS"], auth_level=func.AuthLevel.ANONYMOUS)
def send_confirmation_email(req: func.HttpRequest) -> func.HttpResponse:
    """Send confirmation email after successful subscription order"""
    
    # Handle CORS preflight
    if req.method == "OPTIONS":
        return func.HttpResponse(status_code=200, headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        })
    
    try:
        logger.info("send_confirmation_email function triggered")
        
        # Get SMTP configuration from environment
        smtp_host = os.environ.get('SMTP_HOST')
        smtp_port = int(os.environ.get('SMTP_PORT', '587'))
        smtp_user = os.environ.get('SMTP_USER')
        smtp_pass = os.environ.get('SMTP_PASS')
        mail_from = os.environ.get('MAIL_FROM', 'noreply@example.com')
        
        # Parse request body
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
        
        responsible_email = req_body.get('responsibleEmail')
        second_email = req_body.get('secondResponsibleEmail')
        
        # Skip email if SMTP not configured (dev mode)
        if not smtp_host or not smtp_user:
            logger.warning("SMTP not configured - skipping email in development mode")
            return func.HttpResponse(
                json.dumps({"success": True, "message": "Skipped (SMTP not configured)"}),
                status_code=200,
                mimetype="application/json"
            )
        
        # Generate email content
        subject = f"[CONFIRMATION] Azure Subscription Order: {req_body.get('subscriptionName')}"
        
        html_body = generate_confirmation_email_html(req_body)
        
        # Prepare recipients
        recipients = [responsible_email]
        if second_email:
            recipients.append(second_email)
        
        # Send email via SMTP
        try:
            msg = EmailMessage()
            msg['Subject'] = subject
            msg['From'] = mail_from
            msg['To'] = ', '.join(recipients)
            msg.set_content(generate_confirmation_email_text(req_body))
            msg.add_alternative(html_body, subtype='html')
            
            # Connect and send
            with smtplib.SMTP(smtp_host, smtp_port) as smtp:
                smtp.starttls()
                smtp.login(smtp_user, smtp_pass)
                smtp.send_message(msg)
            
            logger.info(f"✓ Confirmation email sent to {', '.join(recipients)}")
            
            return func.HttpResponse(
                json.dumps({"success": True, "message": "Email sent successfully"}),
                status_code=200,
                mimetype="application/json"
            )
            
        except smtplib.SMTPException as e:
            logger.error(f"SMTP error: {str(e)}")
            # Don't fail the response - email is non-critical
            return func.HttpResponse(
                json.dumps({"success": True, "message": "Order received (email delivery failed)"}),
                status_code=200,
                mimetype="application/json"
            )
    
    except Exception as e:
        logger.error(f"Error in send_confirmation_email: {str(e)}")
        # Don't fail - this is non-critical
        return func.HttpResponse(
            json.dumps({"success": True, "message": "Order received (email service unavailable)"}),
            status_code=200,
            mimetype="application/json"
        )


def generate_confirmation_email_html(data: Dict) -> str:
    """Generate HTML email for order confirmation"""
    return f"""
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ background: linear-gradient(135deg, #003366 0%, #0078D4 100%); color: white; padding: 30px; border-radius: 8px 8px 0 0; text-align: center; }}
        .header h1 {{ margin: 0; font-size: 24px; }}
        .content {{ background: #f9f9f9; padding: 30px; border: 1px solid #e0e0e0; }}
        .section {{ margin-bottom: 20px; }}
        .section-title {{ font-weight: bold; color: #003366; border-bottom: 2px solid #0078D4; padding-bottom: 10px; margin-bottom: 15px; }}
        .field {{ margin: 10px 0; }}
        .label {{ font-weight: bold; color: #003366; }}
        .value {{ margin-left: 10px; }}
        .badge {{ display: inline-block; padding: 5px 10px; border-radius: 4px; font-size: 12px; font-weight: bold; background: #E7F3FF; color: #003366; }}
        .footer {{ background: #f0f0f0; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }}
        .success-banner {{ background: #D4EDDA; border-left: 4px solid #28a745; padding: 15px; margin-bottom: 20px; border-radius: 4px; }}
        .success-banner p {{ margin: 0; color: #155724; font-weight: bold; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📋 Bestellbestätigung</h1>
            <p>Azure Subscription Order Confirmation</p>
        </div>
        
        <div class="content">
            <div class="success-banner">
                <p>✓ Ihre Bestellung wurde erfolgreich eingegeben</p>
                <p>Your order has been successfully submitted</p>
            </div>

            <div class="section">
                <div class="section-title">Subscription Details</div>
                <div class="field">
                    <span class="label">Subscription Name:</span>
                    <span class="value"><strong>{data.get('subscriptionName', 'N/A')}</strong></span>
                </div>
                <div class="field">
                    <span class="label">Project/Vorhaben:</span>
                    <span class="value">{data.get('projectName', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Environments:</span>
                    <span class="value">
                        {' '.join([f'<span class="badge">{env.strip()}</span>' for env in data.get('environments', '').split(',')])}
                    </span>
                </div>
            </div>

            <div class="section">
                <div class="section-title">Requester Details</div>
                <div class="field">
                    <span class="label">Responsible Person:</span>
                    <span class="value">{data.get('responsible', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Email:</span>
                    <span class="value">{data.get('responsibleEmail', 'N/A')}</span>
                </div>
            </div>

            <div class="section" style="background: #FFF3CD; border-left: 4px solid #FFC107; padding: 15px; border-radius: 4px; margin-top: 20px;">
                <p style="margin: 0; color: #856404;"><strong>⏳ Nächste Schritte / Next Steps:</strong></p>
                <p style="margin: 5px 0 0 0; color: #856404; font-size: 14px;">
                    Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt. Sie erhalten eine weitere Benachrichtigung, sobald die Subscription erstellt wird.
                </p>
            </div>
        </div>

        <div class="footer">
            <p>Azure Subscription Ordering System - Contoso University</p>
            <p>Bitte nicht antworten auf diese Email / Please do not reply to this email</p>
        </div>
    </div>
</body>
</html>
    """


def generate_confirmation_email_text(data: Dict) -> str:
    """Generate text version of confirmation email"""
    return f"""
BESTELLBESTÄTIGUNG / ORDER CONFIRMATION
======================================

Subscription Name: {data.get('subscriptionName', 'N/A')}
Project/Vorhaben: {data.get('projectName', 'N/A')}
Environments: {data.get('environments', 'N/A')}

REQUESTER DETAILS
-----------------
Responsible Person: {data.get('responsible', 'N/A')}
Email: {data.get('responsibleEmail', 'N/A')}

NEXT STEPS
----------
Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt.
Your order will be reviewed and approved by our Cloud Team.

Azure Subscription Ordering System - Contoso University
Bitte nicht antworten auf diese Email / Please do not reply to this email
    """


if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Run the worker
    run_worker()