# Service Principal Module

Dieses Modul erstellt einen Azure Service Principal mit den notwendigen Berechtigungen für die Camunda-Anwendung.

## ⚠️ Wichtig: Bootstrap-Anforderung

Der Service Principal kann sich **nicht selbst Berechtigungen erteilen**. Daher:

### Henne-Ei-Problem

1. **Service Principal braucht Rechte** → um Terraform in CI/CD auszuführen
2. **Terraform soll Service Principal erstellen** → aber Terraform braucht Rechte dafür
3. **Admin-Account hat alle Rechte** → kann alles deployen

### Lösung: Zwei-Stufen-Deployment

#### 1. Initiales Deployment (lokal mit Admin)

```bash
cd infra

# Mit Admin-Account anmelden
az login

# Terraform initialisieren
tofu init

# Service Principal erstellen (einmalig)
tofu plan -out=tfplan
tofu apply tfplan
```

**Ergebnis**: Service Principal existiert mit allen nötigen Rechten

#### 2. CI/CD Deployments (laufend mit SP)

Die GitLab Pipeline verwendet den erstellten Service Principal für:
- ✅ Function Apps, Static Web Apps deployen
- ✅ Container Instances, VNets, Key Vaults verwalten
- ❌ **NICHT**: Service Principal Role Assignments ändern

### Wann braucht man den Admin-Account?

Nur für Änderungen am Service Principal selbst:
- 🔐 Secret Rotation (Ablaufdatum)
- 🎭 Role Assignment Änderungen
- 🔧 Permission Updates

**Workflow**:
1. Terraform Code lokal mit Admin anpassen
2. `tofu apply` lokal ausführen
3. Änderungen committen
4. CI/CD verwendet neue Konfiguration

## Role Assignment Lifecycle

Die Role Assignments verwenden `create_before_destroy`:

```hcl
lifecycle {
  create_before_destroy = true
}
```

**Warum?**
- Azure Role Assignments können nicht in-place aktualisiert werden
- Terraform muss sie löschen und neu erstellen
- `create_before_destroy` verhindert Berechtigungslücken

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

> [⇧ **Back to main page**](../README.md)