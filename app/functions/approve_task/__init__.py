import json
from shared.camunda_client import complete_task

def main(req):
    data = req.get_json()

    task_id = data["taskId"]
    approved = data["approved"]

    variables = {
        "approved": {"value": approved}
    }

    complete_task(task_id, variables)

    return {
        "status": 200,
        "body": json.dumps({"status": "completed"})
    }
