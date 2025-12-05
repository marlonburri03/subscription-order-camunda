"""
Camunda Delegate Implementations for Subscription Order Process

This module provides Python implementations for the service tasks in the
Subscription Order Process BPMN workflow. These functions can be called
by Camunda via HTTP connectors or external task workers.
"""

import re
import logging
from typing import Dict, Any, Tuple


def validate_input_data(process_variables: Dict[str, Any]) -> Tuple[bool, str, Dict[str, Any]]:
    """
    Validates the input data from the subscription order form.
    
    Args:
        process_variables: Dictionary containing form data including:
            - responsibleName: Name of the responsible person
            - responsibleShortname: Shortname (e.g., username)
            - projectName: Name of the project
            - projectShortname: Short identifier for the project
            - costCenter: Cost center code
            - description: Project description
    
    Returns:
        Tuple of (is_valid, error_message, validated_data)
        - is_valid: Boolean indicating if validation passed
        - error_message: String with error details (empty if valid)
        - validated_data: Dictionary with cleaned/validated data
    """
    errors = []
    validated = {}
    
    # Validate responsible name
    responsible_name = process_variables.get('responsibleName', '').strip()
    if not responsible_name:
        errors.append("Responsible name is required")
    elif len(responsible_name) < 2:
        errors.append("Responsible name must be at least 2 characters")
    else:
        validated['responsibleName'] = responsible_name
    
    # Validate responsible shortname (alphanumeric, 3-8 chars)
    responsible_shortname = process_variables.get('responsibleShortname', '').strip().lower()
    if not responsible_shortname:
        errors.append("Responsible shortname is required")
    elif not re.match(r'^[a-z0-9]{3,8}$', responsible_shortname):
        errors.append("Responsible shortname must be 3-8 alphanumeric characters")
    else:
        validated['responsibleShortname'] = responsible_shortname
    
    # Validate project name
    project_name = process_variables.get('projectName', '').strip()
    if not project_name:
        errors.append("Project name is required")
    elif len(project_name) < 3:
        errors.append("Project name must be at least 3 characters")
    else:
        validated['projectName'] = project_name
    
    # Validate project shortname (alphanumeric, 3-10 chars)
    project_shortname = process_variables.get('projectShortname', '').strip().lower()
    if not project_shortname:
        errors.append("Project shortname is required")
    elif not re.match(r'^[a-z0-9]{3,10}$', project_shortname):
        errors.append("Project shortname must be 3-10 alphanumeric characters")
    else:
        validated['projectShortname'] = project_shortname
    
    # Validate cost center (optional but if provided must be numeric)
    cost_center = process_variables.get('costCenter', '').strip()
    if cost_center:
        if not re.match(r'^\d{4,10}$', cost_center):
            errors.append("Cost center must be 4-10 digits")
        else:
            validated['costCenter'] = cost_center
    
    # Validate description (optional)
    description = process_variables.get('description', '').strip()
    if description:
        if len(description) > 500:
            errors.append("Description must not exceed 500 characters")
        else:
            validated['description'] = description
    
    is_valid = len(errors) == 0
    error_message = "; ".join(errors) if errors else ""
    
    logging.info(f"Validation result: valid={is_valid}, errors={error_message}")
    
    return is_valid, error_message, validated


def build_subscription_name(process_variables: Dict[str, Any]) -> str:
    """
    Builds the Azure subscription name based on validated process variables.
    
    Naming convention:
        [project_shortname]-[responsible_shortname]-[environment]
    
    Examples:
        - webportal-jsmith-prod
        - analytics-mjones-dev
        - ml-platform-alee-test
    
    Args:
        process_variables: Dictionary containing validated form data
    
    Returns:
        String with the generated subscription name
    """
    project_shortname = process_variables.get('projectShortname', 'unknown').lower()
    responsible_shortname = process_variables.get('responsibleShortname', 'unknown').lower()
    environment = process_variables.get('environment', 'prod').lower()
    
    # Azure subscription names can be up to 64 characters
    # Valid characters: alphanumeric, hyphens, underscores, periods
    subscription_name = f"{project_shortname}-{responsible_shortname}-{environment}"
    
    # Remove any invalid characters and ensure it doesn't exceed 64 chars
    subscription_name = re.sub(r'[^a-z0-9\-_.]', '', subscription_name)
    subscription_name = subscription_name[:64]
    
    logging.info(f"Generated subscription name: {subscription_name}")
    
    return subscription_name


def prepare_subscription_request(process_variables: Dict[str, Any]) -> Dict[str, Any]:
    """
    Prepares the request payload for the create_subscription Azure Function.
    
    Args:
        process_variables: Dictionary containing form data and generated subscription name
    
    Returns:
        Dictionary formatted for the Azure Function HTTP request
    """
    subscription_name = process_variables.get('subscriptionName')
    
    if not subscription_name:
        # Generate it if not already present
        subscription_name = build_subscription_name(process_variables)
    
    request_payload = {
        "subscriptionName": subscription_name,
        "workload": process_variables.get('workload', 'Production'),
        "responsibleName": process_variables.get('responsibleName'),
        "responsibleShortname": process_variables.get('responsibleShortname'),
        "projectName": process_variables.get('projectName'),
        "projectShortname": process_variables.get('projectShortname'),
        "costCenter": process_variables.get('costCenter'),
        "description": process_variables.get('description')
    }
    
    # Add billing account IDs if provided
    if 'billingAccountId' in process_variables:
        request_payload['billingAccountId'] = process_variables['billingAccountId']
    
    if 'enrollmentAccountId' in process_variables:
        request_payload['enrollmentAccountId'] = process_variables['enrollmentAccountId']
    
    logging.info(f"Prepared subscription request: {subscription_name}")
    
    return request_payload


def format_confirmation_message(subscription_data: Dict[str, Any]) -> str:
    """
    Formats a confirmation message for the customer after successful subscription creation.
    
    Args:
        subscription_data: Response from create_subscription function
    
    Returns:
        String with formatted confirmation message
    """
    subscription_id = subscription_data.get('subscription_id', 'N/A')
    subscription_name = subscription_data.get('subscription_name', 'N/A')
    simulation_mode = subscription_data.get('simulation_mode', False)
    
    mode_indicator = "[SIMULATION]" if simulation_mode else ""
    
    message = f"""
{mode_indicator} Azure Subscription Created Successfully

Subscription Details:
- Name: {subscription_name}
- ID: {subscription_id}
- Status: {subscription_data.get('state', subscription_data.get('status', 'Unknown'))}

You can now access your subscription in the Azure Portal:
https://portal.azure.com/#@contoso.onmicrosoft.com/resource/subscriptions/{subscription_id}/overview

Next Steps:
1. Configure resource groups and naming conventions
2. Set up appropriate RBAC permissions
3. Apply Azure Policy compliance standards
4. Configure monitoring and cost alerts

For questions or support, contact the Cloud Services Team.
    """.strip()
    
    return message


def format_error_message(error_type: str, error_details: str, process_variables: Dict[str, Any]) -> str:
    """
    Formats an error message for the customer when subscription creation fails.
    
    Args:
        error_type: Type of error (validation, provisioning, rejection)
        error_details: Detailed error message
        process_variables: Original request data
    
    Returns:
        String with formatted error message
    """
    subscription_name = process_variables.get('subscriptionName', 'Unknown')
    
    if error_type == "validation":
        message = f"""
Subscription Order Validation Failed

Your subscription order for "{subscription_name}" could not be processed due to validation errors:

{error_details}

Please correct the errors and submit a new order.
        """.strip()
    
    elif error_type == "rejection":
        message = f"""
Subscription Order Rejected

Your subscription order for "{subscription_name}" has been rejected by the Cloud Services Team.

Reason: {error_details}

If you believe this is an error, please contact the Cloud Services Team for clarification.
        """.strip()
    
    elif error_type == "provisioning":
        message = f"""
Subscription Provisioning Failed

An error occurred while creating your Azure subscription "{subscription_name}":

{error_details}

The Cloud Services Team has been notified. You will receive an update once the issue is resolved.
        """.strip()
    
    else:
        message = f"""
Subscription Order Error

An unexpected error occurred while processing your subscription order for "{subscription_name}":

{error_details}

Please contact the Cloud Services Team for assistance.
        """.strip()
    
    return message


# Example usage for external task workers
if __name__ == "__main__":
    # Example: Validate sample form data
    sample_data = {
        "responsibleName": "John Smith",
        "responsibleShortname": "jsmith",
        "projectName": "Web Portal",
        "projectShortname": "webportal",
        "costCenter": "123456",
        "description": "Customer-facing web portal for self-service",
        "environment": "prod"
    }
    
    is_valid, errors, validated = validate_input_data(sample_data)
    print(f"Valid: {is_valid}")
    print(f"Errors: {errors}")
    print(f"Validated: {validated}")
    
    if is_valid:
        subscription_name = build_subscription_name(validated)
        print(f"Subscription name: {subscription_name}")
        
        request = prepare_subscription_request({**validated, "subscriptionName": subscription_name})
        print(f"Request: {request}")
