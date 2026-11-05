# Infrastructure

This OpenTofu configuration provisions the complete Azure infrastructure of the ordering system with Camunda as process engine.

![Implemented architecture](../docs/images/implemented-architecture.png)

## Structure

Each module has a single responsibility, can be reused and tested in isolation, and dependencies between resources are explicit.

```text
infra/
├── main.tf              module calls and dependencies
├── variables.tf         input variables
├── terraform.tfvars     values for the development environment
├── outputs.tf           outputs for other systems
├── providers.tf         provider configuration
└── modules/
    ├── resource_group/  resource group with naming convention and tags
    ├── vnet/            VNet, subnets, delegations
    ├── container/       registry, container instances, environment variables
    ├── postgres/        PostgreSQL Flexible Server and firewall
    ├── private_dns/     private DNS zone (private-IP setup only)
    ├── key_vault/       Key Vault, access policies, secrets
    ├── role_assignment/ RBAC for managed identities
    └── web_app/         reserved for a future separate frontend
```

## Resources

| Resource | Name | Configuration |
|---|---|---|
| Resource group | `rg-camunda-dev-ne-01` | North Europe |
| Virtual network | `vnet-camunda-dev-ne-01`, `10.20.7.0/24` | `subnet-aci` `10.20.7.0/26` (delegated to container instances), `subnet-default` `10.20.7.64/26`; only needed for a private-IP setup |
| Container registry | `acrCamundaDev01`, Basic SKU | Camunda pulls by managed identity (`AcrPull`), the pipeline pushes (`AcrPush`); the admin user is enabled because the worker container still uses it |
| Container instance (Camunda) | `camunda-platform` image | Linux, 1 vCPU, 1.5 GB, port 8080, public DNS label |
| PostgreSQL Flexible Server | `psql-camunda-dev-ne-01` | PostgreSQL 15, `B_Standard_B1ms`, 32 GB, zone 1, daily backups (7 days), database `camunda` |
| Managed identity | `aci-identity-camunda` | `AcrPull` on the registry, read access to Key Vault secrets |
| Key Vault | `kv-camunda-dev-ne-01` | Standard, soft delete 90 days |
| Private DNS zone | `camunda.internal` | Only created when `container_ip_address_type = "Private"` |

### Public IP for development

The container instance currently has a **public IP** and DNS label (`container_ip_address_type = "Public"`). VNet peering, private DNS and an Application Gateway are therefore not needed in the development setup. Switching to `"Private"` places the container in `subnet-aci` and creates the private DNS zone; ingress would then go through the hub's Application Gateway.

### Key Vault

Public network access is enabled because the GitLab.com runners need it; the network ACLs allow Azure services and the two subnets. Stored secrets:

- service principal credentials from the bootstrap (`sp-client-id`, `sp-client-secret`, `sp-tenant-id`)
- `postgres-admin-password`, `camunda-admin-password`
- `enrollment-account-id` for subscription creation, if needed

Access policies: the deployment identity can manage secrets; the container identity and the pipeline's service principal can read them.

### PostgreSQL

The Camunda container connects through environment variables; the password comes from Key Vault. The firewall rule `allow-azure-services` (`0.0.0.0`–`0.0.0.0`) allows access from Azure services, which the container instance needs.

```bash
CAMUNDA_DB_DRIVER=org.postgresql.Driver
CAMUNDA_DB_URL=jdbc:postgresql://<postgres-fqdn>:5432/camunda
CAMUNDA_DB_USERNAME=camundaadmin
CAMUNDA_DB_PASSWORD=<from Key Vault>
CAMUNDA_BPM_DATABASE_SCHEMA_UPDATE=true
CAMUNDA_BPM_JOB_EXECUTION_ENABLED=true
CAMUNDA_BPM_AUTHORIZATION_ENABLED=true
```

## Dependencies

```text
Resource group
 ├─ VNet
 │   ├─ PostgreSQL
 │   │   └─ Container (VNet + PostgreSQL)
 │   │       ├─ Private DNS zone (private IP only)
 │   │       └─ Role assignments
 │   └─ Key Vault
 │       └─ Access policies
 └─ Managed identity
     └─ Container registry
```

The order is enforced with `depends_on` in `main.tf`.
