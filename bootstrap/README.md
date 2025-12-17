# Bootstrap State - Service Principal Management

> 📍 **Navigation**: [← Hauptdokumentation](../README.md) · [Umsetzung](../README.md#5-umsetzung) · [5.3.1 Bootstrap](../README.md#531-bootstrap)

⚠️ **Dieser State wird NUR von Admin-Accounts lokal verwaltet!**

Die CI/CD Pipeline in GitLab verwaltet diesen State **NICHT**.

### Sicherheitsprinzipien

1. **Principle of Least Privilege**: Service Principals sollen **minimale Berechtigungen** haben.
2. **Keine Owner-Rechte für CI/CD**: Build Agents sollen Custom Roles mit eingeschränkten Rechten verwenden.
3. **Service Principal kann sich nicht selbst Rechte geben**: Verhindert Privilege Escalation.
4. **Separation of Concerns**: Bootstrap-Infrastruktur getrennt von Anwendungs-Infrastruktur.

## Initial Bootstrap Deployment

**Einmalig durchführen mit Admin-Account** (Domain Admin oder User Access Administrator):

### 1. Azure Login mit Admin

```bash
# Mit Admin-Account anmelden (nicht Service Principal!)
az login

# Subscription setzen
az account set --subscription 00000000-0000-0000-0000-000000000013
```

### 2. Terraform Bootstrap ausführen

```bash
cd bootstrap

# Backend initialisieren
tofu init

# Plan erstellen
tofu plan -out=bootstrap.tfplan

# Service Principal erstellen
tofu apply bootstrap.tfplan
```

### 3. Outputs anzeigen

```bash
# Client ID anzeigen
tofu output service_principal_client_id

# Client Secret anzeigen (sensitive!)
tofu output -raw service_principal_client_secret

# Tenant ID anzeigen
tofu output service_principal_tenant_id
```

### 4. GitLab CI/CD Variables setzen

Die Outputs müssen als **masked + protected** Variables in GitLab hinterlegt werden:

- `ARM_CLIENT_ID` = service_principal_client_id
- `ARM_CLIENT_SECRET` = service_principal_client_secret  
- `ARM_TENANT_ID` = service_principal_tenant_id
- `ARM_SUBSCRIPTION_ID` = 00000000-0000-0000-0000-000000000013

## Service Principal Updates

### Wann braucht man den Admin-Account?

Nur für Änderungen **am Service Principal selbst**:

- **Secret Rotation**: Client Secret erneuern (läuft 2026-12-31 ab)
- **Role Assignments**: Berechtigungen ändern
- **Permissions**: Scope anpassen

## Terraform State

- **State File**: `camunda-bootstrap.tfstate`
- **Storage Account**: `sttfstatene01`
- **Resource Group**: `rg-tfstate-prod-ne-01`
- **Container**: `cnt-camunda-dev-ne-01`

Dieser State ist **komplett getrennt** vom Haupt-Infrastructure State (`camunda-marlob.tfstate`).