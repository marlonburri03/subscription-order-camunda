import json
import logging
import azure.functions as func
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from shared.camunda_client import complete_task

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Approve task function triggered.')
    
    try:
        data = req.get_json()

        task_id = data["taskId"]
        approved = data["approved"]

        variables = {
            "approved": {"value": approved, "type": "Boolean"}
        }

        complete_task(task_id, variables)

        return func.HttpResponse(
            json.dumps({"status": "completed"}),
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
