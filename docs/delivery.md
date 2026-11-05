# Delivery

## Bootstrap

A one-off stack in [`bootstrap/`](../bootstrap) creates the service principal used by the pipeline, with only the roles it needs, and keeps its own state managed by administrators. Its outputs (client ID, secret, tenant) are stored as protected GitLab CI/CD variables. Details: [bootstrap/README.md](../bootstrap/README.md).

## Infrastructure

The platform stack in [`infra/`](../infra) is split into single-purpose modules:

| Module | Resources |
|---|---|
| `resource_group` | Resource group with naming convention and tags |
| `vnet` | VNet, subnets and delegations, prepared for a private-IP setup |
| `container` | Container registry, container instances for Camunda and the worker, environment variables |
| `postgres` | PostgreSQL Flexible Server for the Camunda database |
| `key_vault` | Key Vault, access policies and secrets |
| `role_assignment` | RBAC for managed identities and the pipeline |
| `private_dns` | Private DNS zone, only created for a private-IP setup |
| `web_app` | Reserved for a future separate frontend |

Details: [infra/README.md](../infra/README.md).

## Pipeline

The GitLab pipeline ([`.gitlab-ci.yml`](../.gitlab-ci.yml)) deploys infrastructure, images and process definitions in a fixed order:

| Stage | Purpose | Result |
|---|---|---|
| `validate-plan` | Validate the OpenTofu code and preview changes | Plan for review |
| `apply` | Create or update the infrastructure (a separate manual job can destroy it) | Live infrastructure in Azure |
| `deploy-function` | Build and start the worker container | Worker polls for tasks |
| `build-container` | Build and push the Camunda image with frontend and BPMN | Image in the registry |
| `deploy-bpmn` | Deploy the process definitions to Camunda | Process ready to start |
| `health-check` | Check availability and connectivity | Status report |

The pipeline only runs when it is started manually in the GitLab UI (`CI_PIPELINE_SOURCE == "web"`), not on every push to `main`. This keeps deployments controlled and avoids unnecessary full runs.

## Deployment order

1. **Infrastructure:** OpenTofu creates registry, container instances, database and Key Vault.
2. **Images:** the Camunda and worker images are built and pushed to the registry.
3. **Process definitions:** the BPMN models are deployed to the running engine. In addition, the Camunda image deploys all bundled BPMN files on start (`deploy-changed-only`).
4. **Worker:** the worker container starts and begins polling for external tasks.
5. **Health check:** the pipeline verifies that all components are reachable.

## Trade-off: pipeline-only changes

Because all infrastructure is defined in code, manual changes in the portal are overwritten on the next run, and secrets are only available to the pipeline through managed identities and Key Vault. This is correct from a security standpoint but slows down small experiments. Towards the end of the project, the Camunda and worker images were also built and run locally to shorten feedback loops.
