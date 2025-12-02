import os
import requests
import logging

CAMUNDA_URL = os.getenv("CAMUNDA_URL")
CAMUNDA_USER = os.getenv("CAMUNDA_USERNAME")
CAMUNDA_PASS = os.getenv("CAMUNDA_PASSWORD")

def get_auth():
    if CAMUNDA_USER and CAMUNDA_PASS:
        return (CAMUNDA_USER, CAMUNDA_PASS)
    return None

def start_process(key: str, variables: dict):
    url = f"{CAMUNDA_URL}/process-definition/key/{key}/start"
    logging.info(f"Starting process {key} at {url}")
    response = requests.post(url, json={"variables": variables}, auth=get_auth(), timeout=30)
    response.raise_for_status()
    return response.json()

def get_tasks(process_key: str = None):
    url = f"{CAMUNDA_URL}/task"
    params = {}
    if process_key:
        params["processDefinitionKey"] = process_key
    logging.info(f"Getting tasks from {url}")
    response = requests.get(url, params=params, auth=get_auth(), timeout=30)
    response.raise_for_status()
    return response.json()

def complete_task(task_id: str, variables: dict = None):
    url = f"{CAMUNDA_URL}/task/{task_id}/complete"
    body = {}
    if variables:
        body["variables"] = variables
    logging.info(f"Completing task {task_id}")
    response = requests.post(url, json=body, auth=get_auth(), timeout=30)
    response.raise_for_status()
    return response.status_code == 204