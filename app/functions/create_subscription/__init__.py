import os
import json
import logging
import azure.functions as func
from azure.identity import ClientSecretCredential
import requests

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    try:
        # Get JSON data from request
        req_body = req.get_json()
        subscription_name = req_body.get('subscriptionName')
        
        if not subscription_name:
            return func.HttpResponse(
                json.dumps({"error": "subscriptionName is required"}),
                status_code=400,
                mimetype="application/json"
            )

        # Authenticate with Azure
        credential = ClientSecretCredential(
            tenant_id=os.getenv("AZURE_TENANT_ID"),
            client_id=os.getenv("AZURE_CLIENT_ID"),
            client_secret=os.getenv("AZURE_CLIENT_SECRET"),
        )

        # Get access token
        token = credential.get_token("https://management.azure.com/.default").token

        # Prepare API request
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

        body = {
            "displayName": subscription_name,
            "workload": "Production"
        }

        # Create subscription via Azure REST API
        url = "https://management.azure.com/providers/Microsoft.Subscription/subscriptions?api-version=2021-10-01"
        
        response = requests.post(url, json=body, headers=headers, timeout=30)
        response.raise_for_status()

        result = response.json()

        # Return success response
        return func.HttpResponse(
            json.dumps({
                "status": "created",
                "subscriptionId": result.get("subscriptionId"),
                "subscriptionName": subscription_name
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
        return func.HttpResponse(
            json.dumps({
                "error": "Failed to create subscription",
                "details": str(e)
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
