import os
import requests

CAMUNDA_URL = os.getenv("CAMUNDA_URL")
CAMUNDA_AUTH = (os.getenv("CAMUNDA_USER"), os.getenv("CAMUNDA_PASS"))

def start_process(key: str, variables: dict):
    url = f"{CAMUNDA_URL}/process-definition/key/{key}/start"
    response = requests.post(url, json={"variables": variables}, auth=CAMUNDA_AUTH)
    response.raise_for_status()
    return response.json()

def get_tasks(process_key: str):
    url = f"{CAMUNDA_URL}/task?processDefinitionKey={process_key}"
    response = requests.get(url, auth=CAMUNDA_AUTH)
    response.raise_for_status()
    return response.json()

def complete_task(task_id: str, variables: dict = None):
    url = f"{CAMUNDA_URL}/task/{task_id}/complete"
    body = {}
    if variables:
        body["variables"] = variables
    response = requests.post(url, json=body, auth=CAMUNDA_AUTH)
    response.raise_for_status()
    return response.json()