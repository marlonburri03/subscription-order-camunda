# Architecture

## Process charter

Before modelling in BPMN, the process was described in a structured charter to clarify goals, customers, suppliers, inputs and outputs, and to reveal dependencies early.

| Section | Content |
|---|---|
| **Purpose** | End-to-end ordering of an Azure subscription. All required metadata is captured, validated and approved before a subscription is created automatically. A mandatory approval by the cloud team enforces data quality (cost centre, organisational unit) and governance. |
| **Goals** | 1. Subscriptions are only created when all data is valid and the request is approved. 2. Provisioning is fully automated via REST API within minutes of approval. 3. Invalid input is detected before the process continues. 4. Every subscription gets consistent tags (`responsible`, `orgunit`, `initial_costcenter`, `environment`, `category`). |
| **Trigger** | The requester submits the online order form. |
| **End** | Success: subscription created, confirmation sent. Failure: validation error or rejection. |
| **Upstream** | Demand within the department; cost centre and responsibilities clarified by the requester. |
| **Downstream** | Subscription governance (policies, budgets, RBAC), lifecycle management (cost reviews, offboarding), optional initial deployments. |
| **Suppliers** | Requester (form data), master data (valid organisational units), cloud team (approval), Azure API (provisioning). |
| **Input** | Responsible persons, organisational unit, cost centre, purpose and environments, approval decision. |
| **Output** | Tagged Azure subscription, confirmation to the requester, auditable process and approval history. |

## Process flow

```mermaid
flowchart TD
    start([Requester needs a subscription]) --> form[Fill in order form]
    form --> validate[Validate input]
    validate --> valid{Valid?}
    valid -->|no| err[Validation error]
    valid -->|yes| proc[Start Camunda process]
    proc --> received[Send order received e-mail]
    received --> approval[Approval by the cloud team]
    approval --> ok{Approved?}
    ok -->|no| rejected[Request rejected]
    ok -->|yes| create[Create Azure subscription and tags]
    create --> notify[Send confirmation e-mail]
    err --> done([End])
    rejected --> done
    notify --> done
```

1. **Capture and validation:** the form validates the input in the browser; invalid data never starts a process instance.
2. **Approval:** the process `SubscriptionOrderProcess` starts and sends an order confirmation. The cloud team approves or rejects the request in the Camunda Tasklist.
3. **Provisioning:** on approval, an external task `create-azure-subscription` is created. The worker creates the subscription through the Azure Management API, applies the governance tags and sends a confirmation. In `SIMULATION_MODE` a fake subscription ID is returned (no costs, for tests); in real mode the subscription is created with billing and tags.

The BPMN model ([`Subscription_Order_Process_Final.bpmn`](../processes/Subscription_Order_Process_Final.bpmn)) uses three lanes: customer, cloud team and automation. Details: [processes/README.md](../processes/README.md).

The first drafts from sprint 1, a minimal form and a simple process, were refined over the following sprints:

| First process draft | First form draft |
|---|---|
| ![First BPMN draft](images/first-process-draft.png) | ![First form draft](images/first-order-form-draft.png) |

## Components

```mermaid
graph TB
    subgraph Users
        U[Requester]
        A[Approver]
    end
    F[Frontend<br/>order form]
    C[Camunda engine<br/>BPMN]
    W[Python worker<br/>external tasks]
    AZ[Azure<br/>subscription management]
    KV[Key Vault<br/>secrets]
    IaC[OpenTofu<br/>Infrastructure as Code]

    U -->|submits| F
    F -->|REST API| C
    C -->|approval task| A
    A -->|approve / reject| C
    W -->|poll tasks| C
    W -->|create subscription| AZ
    W -->|read secrets| KV
    IaC -.->|provisions| C & W & KV
```

| Component | Technology | Responsibility | Documentation |
|---|---|---|---|
| Bootstrap | OpenTofu, Entra ID | One-off setup: service principal, roles, state backend | [bootstrap/README.md](../bootstrap/README.md) |
| Infrastructure | OpenTofu | All Azure resources: containers, registry, database, Key Vault, RBAC | [infra/README.md](../infra/README.md) |
| Camunda engine | Docker, Camunda 7.23 | Process orchestration, REST API, Tasklist and Cockpit, hosts the frontend | [docker/README.md](../docker/README.md) |
| BPMN process | BPMN 2.0 | Order received → approval → provisioning → notification | [processes/README.md](../processes/README.md) |
| Python worker | Azure Functions runtime in a container, Azure SDK | Asynchronous task processing, Azure integration, retries, e-mail | [app/README.md](../app/README.md) |
| Frontend | HTML, Tailwind CSS, JavaScript | Order form, REST integration with Camunda | [frontend/README.md](../frontend/README.md) |

**Principles**

- **Separation of concerns:** orchestration (Camunda), execution (worker) and presentation (frontend) are separate.
- **External task pattern:** the engine and the execution logic are decoupled, so both scale and fail independently.
- **Infrastructure as Code:** all infrastructure is versioned and reproducible.
- **Secrets out of the code:** secrets in Key Vault and protected CI/CD variables, a managed identity for the Camunda container, no credentials in the repository. The worker container still pulls with the registry's admin credentials, a known gap (see [retrospective](retrospective.md)).

## Data flow of an order

1. The requester submits the form.
2. The frontend fetches a CSRF token and starts one process instance per selected environment through the Camunda REST API.
3. The worker picks up `send-order-received-email` and sends the order confirmation.
4. An approval task is assigned to the cloud team, who approve or reject it in the Tasklist.
5. On approval, Camunda creates the external task `create-azure-subscription`.
6. The worker polls every 5 seconds, creates the subscription, sets the tags, completes the task and sends the confirmation e-mail.
7. The process instance ends and is kept in the history.

Failures are reported back with `fail` and a retry count; Camunda retries the task later with exponential backoff.

## Azure design

All infrastructure is created with OpenTofu in a dedicated development subscription; the state lives in Azure Blob Storage.

![Implemented architecture](images/implemented-architecture.png)

*Created with draw.io; icons: Microsoft Azure Architecture Icons.*

For development and testing, the Camunda container instance has a **public IP** (`<name>.northeurope.azurecontainer.io:8080`). This deliberately avoids an Application Gateway, VNet peering and private DNS, which lowers cost and speeds up iterations. The container pulls its image from the registry with a managed identity (`AcrPull`), so no registry password is stored.

For production, the design would move behind the landing zone's Application Gateway with WAF, private endpoints and private DNS:

![Target architecture for production](images/target-architecture.png)

*Created with draw.io; icons: Microsoft Azure Architecture Icons.*

The draw.io sources are in [`diagrams/`](diagrams/).

## Decision: Infrastructure as Code vs. manual setup

A weighted scoring model (1 = poor, 5 = very good) compared OpenTofu with manual provisioning in the portal.

| Criterion | Weight | IaC | Manual |
|---|---|:-:|:-:|
| Reproducibility | 25 % | 5 | 2 |
| Setup effort | 15 % | 2 | 4 |
| Effort for changes | 20 % | 4 | 2 |
| Version control | 20 % | 5 | 1 |
| Error-proneness | 15 % | 4 | 2 |
| Documentation | 5 % | 5 | 2 |
| **Weighted score** | | **4.20** | **2.10** |

IaC was chosen. Reproducibility and governance carry 45 % of the weight, the higher initial effort pays off over five sprints with frequent changes, and it reflects current cloud practice. Manual setup is faster to start and easier to debug, but offers no reproducibility, no audit trail and no automation.
