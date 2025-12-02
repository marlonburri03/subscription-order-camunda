import json
from shared.camunda_client import start_process

def main(req):
    data = req.get_json()
    
    variables = {
        "ownerShortname": {"value": data["ownerShortname"]},
        "institute": {"value": data["institute"]},
        "purpose": {"value": data["purpose"]},
        "costCenter": {"value": data["costCenter"]}
    }

    result = start_process("subscription_order", variables)

    return {
        "status": 200,
        "body": json.dumps({
            "processInstanceId": result["id"]
        })
    }
