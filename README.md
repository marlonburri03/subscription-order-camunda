# Azure Subscription Order Process

**A self-service ordering process for Azure subscriptions: a web form starts a BPMN workflow in Camunda, the cloud team approves the request, and a Python worker provisions the subscription with governance tags and notifies the requester by e-mail. Infrastructure and delivery are fully automated with OpenTofu and GitLab CI/CD.**

![Camunda](https://img.shields.io/badge/Camunda%207-FC5D0D?style=flat-square&logo=camunda&logoColor=white)
![BPMN](https://img.shields.io/badge/BPMN%202.0-4A4A4A?style=flat-square)
![Python](https://img.shields.io/badge/Python%20Worker-3776AB?style=flat-square&logo=python&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![OpenTofu](https://img.shields.io/badge/OpenTofu-FFDA18?style=flat-square&logo=opentofu&logoColor=black)
![GitLab CI](https://img.shields.io/badge/GitLab%20CI%2FCD-FC6D26?style=flat-square&logo=gitlab&logoColor=white)

![Azure subscription order process](docs/images/cover.png)

## Why

Subscriptions are often created by hand in the Azure portal: slow, error-prone and poorly documented. It is unclear who requested which subscription and why, and governance rules depend on whoever clicks through the portal. This proof of concept replaces the manual steps with a standardised, traceable and governance-compliant process.

## Highlights

- **BPMN process in Camunda 7:** request → order confirmation → approval by the cloud team → provisioning → confirmation, modelled in lanes for customer, cloud team and automation.
- **External task pattern:** the process engine only orchestrates; a containerised Python worker polls `create-azure-subscription` and `send-order-received-email` tasks, with retries and exponential backoff.
- **Governance by default:** consistent naming (`sub-<unit>-<env>-<project>`) and tags (`responsible`, `orgunit`, `initial_costcenter`, `environment`, `category`) on every subscription.
- **Order form with validation:** responsible persons, organisational unit, cost centre, subscription type and one process instance per selected environment (dev, test, prod).
- **E-mail notifications:** order received immediately, confirmation with subscription details after provisioning.
- **Secrets out of the code:** secrets live in Azure Key Vault and protected CI/CD variables; the Camunda container pulls its image with a managed identity, the worker receives its settings as secure environment variables.
- **Infrastructure as Code:** bootstrap and platform stacks in OpenTofu with remote state; Camunda image, BPMN and worker deployed by a GitLab pipeline.
- **Simulation mode:** the full process runs end to end without creating billable subscriptions.

## Architecture

```mermaid
flowchart LR
    user([Requester]) -->|order form| fe[Frontend<br/>served by Camunda]
    fe -->|REST: start process| cam[Camunda 7 engine<br/>BPMN + Tasklist]
    approver([Cloud team]) -->|approve / reject| cam
    worker[Python worker<br/>Azure Functions runtime] -->|fetchAndLock / complete| cam
    worker -->|create subscription + tags| arm[Azure Management API]
    worker -->|secrets| kv[Azure Key Vault]
    worker -->|SMTP| mail[Requester mailbox]
    cam --- db[(PostgreSQL)]
```

![Implemented Azure architecture](docs/images/implemented-architecture.png)

Details: [architecture](docs/architecture.md) and [delivery pipeline](docs/delivery.md).

## Tech stack

| Area | Technology |
|---|---|
| Process | Camunda Platform 7.23 (Tomcat), BPMN 2.0, Camunda Modeler |
| Worker | Python, Azure Functions programming model in a container, Azure SDK, SMTP |
| Frontend | HTML, Tailwind CSS, vanilla JavaScript (served by Camunda) |
| Azure | Container Instances, Container Registry, PostgreSQL Flexible Server, Key Vault, managed identities |
| Infrastructure as Code | OpenTofu (Terraform-compatible), remote state in Azure Storage |
| CI/CD | GitLab CI/CD |

## Repository structure

```text
processes/   BPMN models and Camunda forms
docker/      Camunda image: Dockerfile, CORS fragment, BPMN auto-deploy script
frontend/    order form (HTML, JavaScript)
app/         Python worker for external tasks (subscriptions, e-mail, health)
bootstrap/   one-off OpenTofu stack: service principal and roles for the pipeline
infra/       platform stack: registry, container instances, PostgreSQL, Key Vault, RBAC
docs/        documentation, diagrams and test recordings
```

## Documentation

| Document | Content |
|---|---|
| [Architecture](docs/architecture.md) | Process charter, BPMN process, components, data flow, Azure design, IaC decision |
| [Delivery](docs/delivery.md) | Bootstrap, infrastructure, pipeline stages and deployment order |
| [Testing](docs/testing.md) | 10 end-to-end test cases with recordings, including a security finding |
| [Project management](docs/project-management.md) | Goals, scope, risks, SWOT, roadmap, sprints |
| [Retrospective](docs/retrospective.md) | Lessons learned, conclusions, next steps |
| [Glossary](docs/glossary.md) | Terms and references |
| [Process](processes/README.md) · [Camunda image](docker/README.md) · [Frontend](frontend/README.md) · [Worker](app/README.md) · [Infrastructure](infra/README.md) · [Bootstrap](bootstrap/README.md) | Component documentation |

## Project context

Individual semester project (2nd semester) of the Higher Diploma in Computer Science, specialisation Cloud Native, winter 2025/26, built as a proof of concept for a university IT department. Delivered in five Scrum sprints with MVP, MLP and MMP releases; 9 of 10 end-to-end tests passed, and the failed test revealed a missing CSRF protection that is documented with a fix. Organisation names, domains and IDs in this repository are pseudonymised (*Contoso University*).

## License

[MIT](LICENSE)

## Author

Marlon Burri, [github.com/marlonburri03](https://github.com/marlonburri03)
