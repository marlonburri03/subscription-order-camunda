"""
Configuration Management for Azure Functions
Centralizes all environment variable handling and defaults
"""
import os
from typing import Optional


class Config:
    """Application configuration from environment variables"""
    
    # Camunda Configuration
    CAMUNDA_URL: str = os.environ.get(
        "CAMUNDA_URL",
        "http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest"
    )
    CAMUNDA_PROCESS_KEY: str = "SubscriptionOrderProcess_Final"
    
    # Azure Configuration
    AZURE_SUBSCRIPTION_ID: str = os.environ.get("AZURE_SUBSCRIPTION_ID", "")
    AZURE_TENANT_ID: str = os.environ.get("AZURE_TENANT_ID", "")
    AZURE_CLIENT_ID: str = os.environ.get("AZURE_CLIENT_ID", "")
    AZURE_CLIENT_SECRET: str = os.environ.get("AZURE_CLIENT_SECRET", "")
    
    AZURE_BILLING_ACCOUNT: str = os.environ.get("AZURE_BILLING_ACCOUNT", "")
    AZURE_BILLING_PROFILE: str = os.environ.get("AZURE_BILLING_PROFILE", "")
    AZURE_INVOICE_SECTION: str = os.environ.get("AZURE_INVOICE_SECTION", "")
    AZURE_MANAGEMENT_GROUP_ID: str = os.environ.get(
        "AZURE_MANAGEMENT_GROUP_ID",
        "/providers/Microsoft.Management/managementGroups/mg-root"
    )
    
    # SMTP Configuration
    SMTP_HOST: Optional[str] = os.environ.get("SMTP_HOST")
    SMTP_PORT: int = int(os.environ.get("SMTP_PORT", "587"))
    SMTP_USER: Optional[str] = os.environ.get("SMTP_USER")
    SMTP_PASS: Optional[str] = os.environ.get("SMTP_PASS")
    MAIL_FROM: str = os.environ.get("MAIL_FROM", SMTP_USER or "noreply@example.com")
    
    # Feature Flags
    SIMULATION_MODE: bool = os.environ.get("SIMULATION_MODE", "false").lower() == "true"
    
    # Worker Configuration
    WORKER_ID: str = "azure-subscription-worker"
    EXTERNAL_TASK_TOPIC: str = "create-azure-subscription"
    EXTERNAL_TASK_LOCK_DURATION: int = 60000  # 60 seconds
    WORKER_POLL_INTERVAL: int = 5  # 5 seconds
    
    # Timeouts
    REQUEST_TIMEOUT: int = 30  # seconds
    HEALTH_CHECK_TIMEOUT: int = 5  # seconds
    
    # Retry Configuration
    MAX_RETRIES: int = 5
    RETRY_BACKOFF_FACTOR: float = 1.0  # 1s, 2s, 4s, 8s, 16s
    
    # Idempotency
    IDEMPOTENCY_TTL: int = 3600  # 1 hour
    
    @classmethod
    def validate(cls) -> list[str]:
        """Validate critical configuration"""
        errors = []
        
        if not cls.CAMUNDA_URL:
            errors.append("CAMUNDA_URL is required")
        
        if not cls.SIMULATION_MODE:
            # Only validate Azure config if not in simulation mode
            if not cls.AZURE_CLIENT_ID:
                errors.append("AZURE_CLIENT_ID is required (unless SIMULATION_MODE=true)")
            if not cls.AZURE_CLIENT_SECRET:
                errors.append("AZURE_CLIENT_SECRET is required (unless SIMULATION_MODE=true)")
            if not cls.AZURE_TENANT_ID:
                errors.append("AZURE_TENANT_ID is required (unless SIMULATION_MODE=true)")
        
        return errors
    
    @classmethod
    def log_config(cls):
        """Log non-sensitive configuration for debugging"""
        return {
            "CAMUNDA_URL": cls.CAMUNDA_URL,
            "SIMULATION_MODE": cls.SIMULATION_MODE,
            "WORKER_ID": cls.WORKER_ID,
            "SMTP_CONFIGURED": bool(cls.SMTP_HOST and cls.SMTP_USER),
            "MAX_RETRIES": cls.MAX_RETRIES,
        }
