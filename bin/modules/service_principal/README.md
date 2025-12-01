# Service Principal Module

Dieses Modul erstellt einen Azure Service Principal mit den notwendigen Berechtigungen für die Camunda-Anwendung.

## Verwendung

```hcl
module "service_principal" {
  source = "./modules/service_principal"

  service_principal_name  = "camunda-subscription-creator"
  secret_expiration_date  = "2026-12-31T23:59:59Z"
  role_definition_name    = "Contributor"
  resource_group_name     = var.resource_group_name
  location                = var.location
}
```

## Outputs

Nach dem Deployment kannst du die Credentials mit folgenden Befehlen abrufen:

```bash
# Client ID
terraform output -raw service_principal_client_id

# Client Secret (sensibel!)
terraform output -raw service_principal_client_secret

# Tenant ID
terraform output -raw service_principal_tenant_id
```

## Environment Variables setzen

```bash
# Für .env Datei
echo "AZURE_TENANT_ID=$(terraform output -raw service_principal_tenant_id)" > app/.env
echo "AZURE_CLIENT_ID=$(terraform output -raw service_principal_client_id)" >> app/.env
echo "AZURE_CLIENT_SECRET=$(terraform output -raw service_principal_client_secret)" >> app/.env
```

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| service_principal_name | Name of the Service Principal | `string` | `"camunda-subscription-creator"` | no |
| secret_expiration_date | Expiration date for the client secret | `string` | `"2026-12-31T23:59:59Z"` | no |
| role_definition_name | Azure role to assign | `string` | `"Contributor"` | no |
| resource_group_name | Name of the resource group | `string` | n/a | yes |
| location | Azure region | `string` | n/a | yes |

## Outputs

| Name | Description | Sensitive |
|------|-------------|-----------|
| client_id | Application (client) ID | no |
| client_secret | Client secret | yes |
| tenant_id | Azure AD Tenant ID | no |
| object_id | Object ID of the Service Principal | no |
| application_id | Application ID | no |
| display_name | Display name of the Service Principal | no |

## Wichtige Hinweise

- Das Client Secret wird als **sensitive output** markiert und sollte sicher gespeichert werden
- Das Secret läuft nach dem angegebenen Datum ab und muss erneuert werden
- Der Service Principal erhält standardmässig die **Contributor**-Rolle auf Subscription-Level
- Für Subscription-Erstellung werden eventuell höhere Berechtigungen benötigt (Owner-Rolle)
