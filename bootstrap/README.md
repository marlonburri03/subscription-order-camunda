# Bootstrap: service principal

One-off OpenTofu run that creates the service principal used by the pipeline, with minimal, clearly scoped roles and a separate state managed by administrators.

```mermaid
flowchart LR
    Admin["Administrator<br/>az login"] --> Init["tofu init / plan / apply"]
    Init --> App["Entra ID application"]
    App --> SP["Service principal"]
    SP --> Secret["Client secret"]
    SP --> R1["Contributor<br/>management subscription"]
    SP --> R2["Storage Blob Data Contributor<br/>state storage"]
    SP --> R3["Contributor<br/>target subscription"]
    SP --> R4["User Access Administrator<br/>target subscription"]
    SP --> Outputs["Outputs"] --> CI["GitLab CI/CD variables"]
```

**Principles:** an administrator runs it once and keeps full control over permissions; the service principal only gets the roles it needs (no Owner); the bootstrap state is separate from the infrastructure state.

## Files

| File | Purpose |
|---|---|
| `backend.tf` | Remote state in Azure Blob Storage (`camunda-bootstrap.tfstate`) |
| `main.tf` | Provider setup and module call |
| `variables.tf`, `terraform.tfvars` | Inputs |
| `modules/service_principal` | Application, service principal, secret and role assignments |
| `outputs.tf` | Client ID, secret, tenant and object IDs for the pipeline |

## Roles

| Scope | Role | Reason |
|---|---|---|
| Management subscription | Contributor | In case resources are needed there |
| State storage | Storage Blob Data Contributor | Access to the state container |
| Target subscription | Contributor | Deploy the infrastructure |
| Target subscription | User Access Administrator | Role assignments for managed identities, e.g. `AcrPull` |

## Run (once, locally, as administrator)

```bash
az login
az account set --subscription <management-subscription-id>

cd bootstrap
tofu init
tofu plan
tofu apply

tofu output service_principal_client_id
tofu output -raw service_principal_client_secret
tofu output service_principal_tenant_id
```

Store the values as `ARM_CLIENT_ID`, `ARM_CLIENT_SECRET` (masked) and `ARM_TENANT_ID` in GitLab. The secret has a fixed expiry date and must be rotated.

## State

The state lives in a storage account in the management subscription, separate from the infrastructure state and owned by administrators:

```text
Management subscription
└── rg-tfstate-prod-ne-01
    └── sttfstatene01
        └── cnt-camunda-dev-ne-01
            └── camunda-bootstrap.tfstate
```
