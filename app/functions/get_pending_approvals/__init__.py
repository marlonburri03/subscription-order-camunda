import json
import logging
import azure.functions as func
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from shared.camunda_client import get_tasks

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Get pending approvals function triggered.')
    
    try:
        tasks = get_tasks("subscription_order")

        approval_tasks = [
            {
                "id": t["id"],
                "name": t["name"],
                "processInstanceId": t["processInstanceId"]
            }
            for t in tasks if "Approval" in t.get("name", "")
        ]

        return func.HttpResponse(
            json.dumps(approval_tasks),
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
