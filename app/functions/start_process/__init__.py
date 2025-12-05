import json
import logging
import azure.functions as func
import requests
import os

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Start process function triggered - acting as CORS proxy to Camunda.')
    
    # Get Camunda URL from environment or use default
    camunda_url = os.environ.get(
        'CAMUNDA_URL',
        'http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest'
    )
    start_process_url = f"{camunda_url}/process-definition/key/SubscriptionOrderProcess/start"
    
    try:
        # Get form data from frontend
        data = req.get_json()
        
        # Format data for Camunda REST API (with variables wrapper)
        camunda_payload = {
            "variables": {
                "responsible": {
                    "value": data.get("responsible", ""),
                    "type": "String"
                },
                "responsibleEmail": {
                    "value": data.get("responsibleEmail", ""),
                    "type": "String"
                },
                "orgunit": {
                    "value": data.get("orgunit", ""),
                    "type": "String"
                },
                "cost_center": {
                    "value": data.get("cost_center", ""),
                    "type": "String"
                },
                "subscriptionType": {
                    "value": data.get("subscriptionType", "devtest"),
                    "type": "String"
                },
                "workload": {
                    "value": data.get("workload", "DevTest"),
                    "type": "String"
                },
                "environments": {
                    "value": data.get("environments", ""),
                    "type": "String"
                },
                "termsAgreed": {
                    "value": data.get("termsAgreed", False),
                    "type": "Boolean"
                }
            }
        }
        
        logging.info(f"Forwarding request to Camunda: {start_process_url}")
        logging.info(f"Payload: {json.dumps(camunda_payload)}")
        
        # Forward to Camunda REST API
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
                json.dumps({
                    "processInstanceId": result.get("id", "N/A"),
                    "success": True
                }),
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
                json.dumps({
                    "error": error_msg,
                    "success": False
                }),
                status_code=response.status_code,
                mimetype="application/json"
            )
            
    except requests.exceptions.RequestException as e:
        logging.error(f"Network error connecting to Camunda: {str(e)}")
        return func.HttpResponse(
            json.dumps({
                "error": f"Could not connect to Camunda: {str(e)}",
                "success": False
            }),
            status_code=503,
            mimetype="application/json"
        )
    except Exception as e:
        logging.error(f"Error in start_process function: {str(e)}")
        return func.HttpResponse(
            json.dumps({
                "error": str(e),
                "success": False
            }),
            status_code=500,
            mimetype="application/json"
        )
