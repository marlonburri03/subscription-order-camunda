import json
from shared.camunda_client import get_tasks

def main(req):
    tasks = get_tasks("subscription_order")

    approval_tasks = [
        {
            "id": t["id"],
            "name": t["name"],
            "processInstanceId": t["processInstanceId"]
        }
        for t in tasks if "Approval" in t["name"]
    ]

    return {
        "status": 200,
        "body": json.dumps(approval_tasks)
    }
