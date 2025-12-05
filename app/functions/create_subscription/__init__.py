import os
import json
import logging
import uuid
import time
import azure.functions as func
from azure.identity import ClientSecretCredential
import requests


def create_simulated_subscription(subscription_name, workload="Production"):
    """
    Create a simulated subscription response for testing without actual Azure API calls.
    Returns a mock response matching the actual Azure subscription creation response format.
    """
    subscription_id = str(uuid.uuid4())
    subscription_alias = f"alias-{subscription_name.lower().replace(' ', '-')}"
    
    logging.info(f"[SIMULATION MODE] Creating simulated subscription: {subscription_name}")
    logging.info(f"[SIMULATION MODE] Generated subscription ID: {subscription_id}")
    
    # Simulate processing time (actual API takes 30-120 seconds)
    time.sleep(2)
    
    mock_response = {
        "id": f"/providers/Microsoft.Subscription/aliases/{subscription_alias}",
        "name": subscription_alias,
        "type": "Microsoft.Subscription/aliases",
        "properties": {
            "subscriptionId": subscription_id,
            "displayName": subscription_name,
            "provisioningState": "Succeeded",
            "acceptOwnershipState": "Completed",
            "workload": workload,
            "billingScope": "/providers/Microsoft.Billing/billingAccounts/SIMULATED/enrollmentAccounts/SIMULATED",
            "subscriptionOwnerId": "SIMULATED-OWNER-ID",
            "managementGroupId": "/providers/Microsoft.Management/managementGroups/SIMULATED-MG",
            "createdTime": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
    }
    
    logging.info(f"[SIMULATION MODE] Subscription created successfully: {subscription_id}")
    
    return {
        "success": True,
        "subscription_id": subscription_id,
        "subscription_name": subscription_name,
        "alias_name": subscription_alias,
        "state": "Succeeded",
        "message": "Subscription created successfully (SIMULATED)",
        "simulation_mode": True,
        "details": mock_response
    }


def get_billing_accounts(headers):
    """
    Retrieve billing accounts and enrollment accounts accessible to the Service Principal.
    Returns the first available billing account and enrollment account.
    """
    try:
        url = "https://management.azure.com/providers/Microsoft.Billing/billingAccounts?api-version=2020-05-01"
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        accounts = result.get("value", [])
        
        if not accounts:
            logging.warning("No billing accounts found")
            return None
        
        # Get the first billing account
        billing_account = accounts[0]
        billing_account_id = billing_account.get("name")
        
        # Get enrollment accounts for this billing account
        enrollment_url = f"https://management.azure.com{billing_account.get('id')}/enrollmentAccounts?api-version=2020-05-01"
        enrollment_response = requests.get(enrollment_url, headers=headers, timeout=30)
        enrollment_response.raise_for_status()
        
        enrollment_result = enrollment_response.json()
        enrollment_accounts = enrollment_result.get("value", [])
        
        if not enrollment_accounts:
            logging.warning("No enrollment accounts found")
            return None
        
        enrollment_account_id = enrollment_accounts[0].get("name")
        
        return {
            "billingAccountId": billing_account_id,
            "enrollmentAccountId": enrollment_account_id
        }
    
    except requests.exceptions.RequestException as e:
        logging.error(f"Error retrieving billing accounts: {str(e)}")
        return None


def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    try:
        # Check if simulation mode is enabled
        simulation_mode = os.getenv("SIMULATION_MODE", "false").lower() == "true"
        
        # Get JSON data from request
        req_body = req.get_json()
        subscription_name = req_body.get('subscriptionName')
        workload = req_body.get('workload', 'Production')  # Production or DevTest
        billing_account_id = req_body.get('billingAccountId')
        enrollment_account_id = req_body.get('enrollmentAccountId')
        
        # Optional Camunda process variables
        process_variables = {
            "responsible_name": req_body.get('responsibleName'),
            "responsible_shortname": req_body.get('responsibleShortname'),
            "project_name": req_body.get('projectName'),
            "project_shortname": req_body.get('projectShortname'),
            "cost_center": req_body.get('costCenter'),
            "description": req_body.get('description')
        }
        
        if not subscription_name:
            return func.HttpResponse(
                json.dumps({"error": "subscriptionName is required"}),
                status_code=400,
                mimetype="application/json"
            )

        # **SIMULATION MODE**: Return mock response without calling Azure API
        if simulation_mode:
            logging.info("=" * 60)
            logging.info("SIMULATION MODE ENABLED")
            logging.info("=" * 60)
            logging.info(f"Request: subscriptionName={subscription_name}, workload={workload}")
            logging.info(f"Process variables: {json.dumps(process_variables, indent=2)}")
            
            simulated_result = create_simulated_subscription(subscription_name, workload)
            
            return func.HttpResponse(
                json.dumps(simulated_result, indent=2),
                status_code=200,
                mimetype="application/json"
            )
        
        # **PRODUCTION MODE**: Proceed with actual Azure API calls
        logging.info("Production mode enabled - creating actual Azure subscription")

        # Authenticate with Azure
        credential = ClientSecretCredential(
            tenant_id=os.getenv("AZURE_TENANT_ID"),
            client_id=os.getenv("AZURE_CLIENT_ID"),
            client_secret=os.getenv("AZURE_CLIENT_SECRET"),
        )

        # Get access token
        token = credential.get_token("https://management.azure.com/.default").token

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

        # Step 1: Get billing account and enrollment account if not provided
        if not billing_account_id or not enrollment_account_id:
            logging.info("Retrieving billing accounts and enrollment accounts...")
            billing_info = get_billing_accounts(headers)
            
            if not billing_info:
                return func.HttpResponse(
                    json.dumps({
                        "error": "No billing accounts found. Ensure the Service Principal has proper EA permissions."
                    }),
                    status_code=403,
                    mimetype="application/json"
                )
            
            billing_account_id = billing_info.get('billingAccountId')
            enrollment_account_id = billing_info.get('enrollmentAccountId')
            
            logging.info(f"Using billing account: {billing_account_id}, enrollment account: {enrollment_account_id}")

        # Step 2: Create subscription using Alias API (EA-compatible)
        alias_name = f"sub-{uuid.uuid4().hex[:8]}"
        billing_scope = f"/providers/Microsoft.Billing/billingAccounts/{billing_account_id}/enrollmentAccounts/{enrollment_account_id}"
        
        body = {
            "properties": {
                "billingScope": billing_scope,
                "displayName": subscription_name,
                "workload": workload
            }
        }

        # Create subscription via Azure Subscription Alias API
        url = f"https://management.azure.com/providers/Microsoft.Subscription/aliases/{alias_name}?api-version=2021-10-01"
        
        logging.info(f"Creating subscription with alias: {alias_name}")
        response = requests.put(url, json=body, headers=headers, timeout=30)
        response.raise_for_status()

        result = response.json()
        
        # Step 3: Poll for completion (subscription creation is async)
        subscription_id = result.get("properties", {}).get("subscriptionId")
        provisioning_state = result.get("properties", {}).get("provisioningState")
        
        logging.info(f"Initial provisioning state: {provisioning_state}")
        
        # Wait for provisioning to complete (max 2 minutes)
        max_attempts = 24
        attempt = 0
        
        while provisioning_state == "Accepted" and attempt < max_attempts:
            time.sleep(5)
            attempt += 1
            
            check_response = requests.get(url, headers=headers, timeout=30)
            check_response.raise_for_status()
            check_result = check_response.json()
            
            provisioning_state = check_result.get("properties", {}).get("provisioningState")
            subscription_id = check_result.get("properties", {}).get("subscriptionId")
            
            logging.info(f"Attempt {attempt}: Provisioning state: {provisioning_state}")

        if provisioning_state != "Succeeded":
            return func.HttpResponse(
                json.dumps({
                    "success": False,
                    "status": "pending",
                    "provisioningState": provisioning_state,
                    "subscription_id": subscription_id,
                    "subscription_name": subscription_name,
                    "message": "Subscription creation in progress. Check status later.",
                    "simulation_mode": False
                }),
                status_code=202,
                mimetype="application/json"
            )

        # Return success response
        return func.HttpResponse(
            json.dumps({
                "success": True,
                "status": "created",
                "subscription_id": subscription_id,
                "subscription_name": subscription_name,
                "billing_scope": billing_scope,
                "workload": workload,
                "message": "Subscription created successfully",
                "simulation_mode": False
            }),
            status_code=200,
            mimetype="application/json"
        )

    except ValueError as e:
        logging.error(f"Invalid JSON: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON in request body"}),
            status_code=400,
            mimetype="application/json"
        )
    
    except requests.exceptions.HTTPError as e:
        logging.error(f"Azure API error: {str(e)}")
        error_details = str(e)
        
        # Try to extract error details from response
        try:
            if e.response is not None:
                error_body = e.response.json()
                error_details = error_body.get("error", {}).get("message", str(e))
        except:
            pass
        
        return func.HttpResponse(
            json.dumps({
                "error": "Failed to create subscription",
                "details": error_details,
                "hint": "Ensure the Service Principal has Owner role on the Enrollment Account"
            }),
            status_code=500,
            mimetype="application/json"
        )
    
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        return func.HttpResponse(
            json.dumps({
                "error": "Internal server error",
                "details": str(e)
            }),
            status_code=500,
            mimetype="application/json"
        )
