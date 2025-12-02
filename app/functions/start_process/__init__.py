import json
import logging
import azure.functions as func
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from shared.camunda_client import start_process

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Start process function triggered.')
    
    try:
        data = req.get_json()
        
        variables = {
            "ownerShortname": {"value": data["ownerShortname"]},
            "institute": {"value": data["institute"]},
            "purpose": {"value": data["purpose"]},
            "costCenter": {"value": data["costCenter"]}
        }

        result = start_process("subscription_order", variables)

        return func.HttpResponse(
            json.dumps({"processInstanceId": result["id"]}),
            status_code=200,
            mimetype="application/json"
        )
    except Exception as e:
        logging.error(f"Error: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            status_code=500,
            mimetype="application/json"
        )
