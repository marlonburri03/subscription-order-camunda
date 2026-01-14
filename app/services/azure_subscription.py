"""
Azure Subscription Service
Handles Azure subscription creation via Management API
"""
import logging
import os
import time
import requests
from typing import Dict, Any
from datetime import datetime
from azure.identity import ClientSecretCredential, DefaultAzureCredential

logger = logging.getLogger(__name__)


class AzureSubscriptionService:
    """Service for creating Azure Subscriptions via Management API"""
    
    MANAGEMENT_API_VERSION = "2021-10-01"
    BASE_URL = "https://management.azure.com"
    
    def __init__(self, config, simulation_mode: bool = False):
        self.config = config
        self.simulation_mode = simulation_mode
        self.credential = None
        self.access_token = None
        
        if not self.simulation_mode:
            self._initialize_credentials()
    
    def _initialize_credentials(self):
        """Initialize Azure credentials"""
        try:
            client_id = self.config.AZURE_CLIENT_ID
            client_secret = self.config.AZURE_CLIENT_SECRET
            tenant_id = self.config.AZURE_TENANT_ID
            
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
        subscription_type: str,
        environments: str,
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
                subscription_name, subscription_type, environments, responsible, orgunit, cost_center
            )
        
        try:
            logging.info(f"Creating Azure Subscription: {subscription_name}")
            
            alias_name = self._generate_alias_name(subscription_name)
            subscription_id = self._create_subscription_alias(
                alias_name, subscription_name, environments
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
                environments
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
        self, alias_name: str, subscription_name: str, environments: str
    ) -> str:
        """Create subscription alias via Azure Management API"""
        url = f"{self.BASE_URL}/providers/Microsoft.Subscription/aliases/{alias_name}?api-version={self.MANAGEMENT_API_VERSION}"
        
        # Derive workload from environments: Production if 'Production' is in environments, else DevTest
        workload = "Production" if "Production" in environments else "DevTest"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "properties": {
                "displayName": subscription_name,
                "workload": workload,
                "billingScope": f"/providers/Microsoft.Billing/billingAccounts/{self.config.AZURE_BILLING_ACCOUNT}/billingProfiles/{self.config.AZURE_BILLING_PROFILE}/invoiceSections/{self.config.AZURE_INVOICE_SECTION}",
                "managementGroupId": self.config.AZURE_MANAGEMENT_GROUP_ID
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
        environments: str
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
                    "Environments": environments,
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
        subscription_type: str,
        environments: str,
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
                    "Environments": environments,
                    "CreatedBy": "Camunda-Automation"
                }
            }
        }
