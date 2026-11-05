# External task worker

The worker executes the automated steps of the ordering process. It runs as a **containerised Python app on the Azure Functions runtime** in an Azure Container Instance and polls Camunda for external tasks:

- `send-order-received-email`: confirm the order right after submission
- `create-azure-subscription`: create the subscription, apply the tags and send the confirmation

This follows Camunda's **external task pattern**: the BPMN model orchestrates, the worker executes.

> The worker uses the Azure Functions programming model (timer triggers, HTTP route) with the Functions runtime inside a container, **not** a Function App service. It keeps the trigger abstractions and host configuration while giving full control over the container.

## Overview

```mermaid
flowchart TB
    subgraph Worker["Container instance: worker"]
        SubWorker["Subscription worker<br/>timer, every 5 s"]
        EmailWorker["Order received worker<br/>timer, every 5 s"]
        HealthFunc["Health function<br/>GET /health"]
    end
    Camunda["Camunda engine"]
    Azure["Azure Management API"]
    SMTP["SMTP server"]

    SubWorker -->|fetchAndLock create-azure-subscription| Camunda
    EmailWorker -->|fetchAndLock send-order-received-email| Camunda
    SubWorker -->|create subscription| Azure
    SubWorker -->|confirmation e-mail| SMTP
    EmailWorker -->|order received e-mail| SMTP
    SubWorker -.->|complete / fail| Camunda
    EmailWorker -.->|complete / fail| Camunda
```

Benefits: decoupling (Camunda orchestrates, the worker executes), independent scaling, automatic retries, and every step stays visible in Camunda.

## Structure

```text
app/
├── function_app.py           two timer functions and the health endpoint
├── config.py                 configuration from environment variables
├── utils.py                  HTTP retries and idempotency cache
├── services/
│   ├── validators.py         input validation (required fields, formats)
│   ├── camunda_worker.py     external task client: fetchAndLock, complete, fail
│   ├── azure_subscription.py subscription creation (real or simulation), tagging
│   └── email_service.py      HTML and text templates, SMTP delivery
├── Dockerfile                image with the Functions runtime
├── requirements.txt
└── host.json                 runtime configuration (timeouts, logging)
```

## Functions

| Function | Trigger | Topic | Tasks |
|---|---|---|---|
| Subscription worker | Timer, every 5 s | `create-azure-subscription` | Fetch task, create subscription (real or simulation), apply tags, send confirmation, `complete` or `fail` |
| Order received worker | Timer, every 5 s | `send-order-received-email` | Fetch task, send the order received e-mail |
| Health | HTTP `GET /health`, anonymous | – | Check Camunda reachability, report worker status |

```mermaid
sequenceDiagram
    autonumber
    participant U as Requester
    participant F as Frontend
    participant C as Camunda
    participant W as Worker
    participant A as Azure
    participant M as Mailbox
    U->>F: submit order form
    F->>C: POST /process-definition/key/.../start
    C-->>F: process instance ID
    W->>C: fetchAndLock send-order-received-email
    W->>M: order received e-mail
    W->>C: complete
    Note over C: manual approval by the cloud team
    W->>C: fetchAndLock create-azure-subscription
    W->>A: create subscription and tags
    A-->>W: subscription ID
    W->>M: confirmation e-mail
    W->>C: complete with result variables
```

Timing: the order received e-mail arrives within about 5–10 s; after approval, provisioning and confirmation take about 10–20 s.

## Configuration

All settings come from environment variables (see `config.py`), provided as GitLab CI/CD variables or from Key Vault.

```bash
CAMUNDA_URL=http://<camunda-host>:8080/engine-rest
CAMUNDA_USERNAME=<user>             # HTTP basic auth against Camunda
CAMUNDA_PASSWORD=<password>

AZURE_SUBSCRIPTION_ID=<subscription-id>
AZURE_TENANT_ID=<tenant-id>
AZURE_CLIENT_ID=<client-id>
AZURE_CLIENT_SECRET=<secret>
AZURE_MANAGEMENT_GROUP_ID=/providers/Microsoft.Management/managementGroups/<root>

SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=<user>
SMTP_PASS=<password>
MAIL_FROM=<sender>
```

## Error handling

- **HTTP requests** (`utils.py`): retries on 429, 500, 502, 503 and 504 with exponential backoff (1 s → 2 s → 4 s), at most three attempts.
- **External tasks:** on failure the worker calls `fail(taskId, errorMessage, retries=3)`; Camunda retries the task later with an increasing timeout.

## Deployment

The image is based on `mcr.microsoft.com/azure-functions/python:4-python3.11`. The pipeline stage `deploy-function` builds it, pushes it to Azure Container Registry and runs it as the container instance `function-worker` with `az container create`. Settings are passed as environment variables, secrets as secure environment variables; the registry is accessed with its admin credentials, which should be replaced by a managed identity. The worker exposes `/health` for probes.
