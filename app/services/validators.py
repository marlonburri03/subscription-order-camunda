"""
Validators for input data
"""
import re
from typing import Dict, Any, List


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
