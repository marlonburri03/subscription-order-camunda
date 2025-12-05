# Bootstrap State - Service Principal Management

⚠️ **Dieser State wird NUR von Admin-Accounts lokal verwaltet!**

Die CI/CD Pipeline in GitLab verwaltet diesen State **NICHT**.

## Warum separate States?

Gemäss [Azure Best Practices für CI/CD Governance](https://learn.microsoft.com/en-us/devops/operate/governance-cicd):

### Sicherheitsprinzipien

1. **Principle of Least Privilege**: Service Principals sollen **minimale Berechtigungen** haben
2. **Keine Owner-Rechte für CI/CD**: Build Agents sollen Custom Roles mit eingeschränkten Rechten verwenden
3. **Service Principal kann sich nicht selbst Rechte geben**: Verhindert Privilege Escalation
4. **Separation of Concerns**: Bootstrap-Infrastruktur getrennt von Anwendungs-Infrastruktur

### Architektur

```
bootstrap/                  (Admin-managed)
├── Service Principal
├── Role Assignments
└── Separate Terraform State

bin/                        (CI/CD-managed)
├── Infrastructure
├── Applications
└── Referenziert SP via remote_state
```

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

- 🔐 **Secret Rotation**: Client Secret erneuern (läuft 2026-12-31 ab)
- 🎭 **Role Assignments**: Berechtigungen ändern
- 🔧 **Permissions**: Scope anpassen

### Workflow für SP-Änderungen

1. **Lokal mit Admin-Account anmelden**
   ```bash
   az login
   cd bootstrap
   ```

2. **Terraform Code anpassen**
   ```bash
   # z.B. Secret Expiration verlängern
   # Edit: variables.tf → secret_expiration_date = "2027-12-31T23:59:59Z"
   ```

3. **Apply mit Admin ausführen**
   ```bash
   tofu plan
   tofu apply
   ```

4. **Bei Secret-Rotation: GitLab aktualisieren**
   ```bash
   # Neues Secret in GitLab CI/CD Variable ARM_CLIENT_SECRET setzen
   tofu output -raw service_principal_client_secret
   ```

5. **Änderungen committen**
   ```bash
   git add bootstrap/
   git commit -m "Update Service Principal secret expiration"
   git push
   ```

## Terraform State

- **State File**: `camunda-bootstrap.tfstate`
- **Storage Account**: `sttfstatene01`
- **Resource Group**: `rg-tfstate-prod-ne-01`
- **Container**: `cnt-camunda-dev-ne-01`

Dieser State ist **komplett getrennt** vom Haupt-Infrastructure State (`camunda-marlob.tfstate`).

## Was macht das Service Principal Module?

### Erstellte Ressourcen

1. **Azure AD Application**: `camunda-subscription-creator`
2. **Service Principal**: Mit Client Secret
3. **Role Assignment 1**: Contributor auf Subscription-Level
4. **Role Assignment 2**: Storage Blob Data Contributor für Terraform State

### Berechtigungen

Der Service Principal kann:

- ✅ Ressourcen erstellen/ändern/löschen (Contributor)
- ✅ Terraform State lesen/schreiben (Storage Blob Data Contributor)
- ✅ Function Apps deployen
- ✅ Static Web Apps deployen
- ❌ **NICHT**: Eigene Role Assignments ändern (verhindert Privilege Escalation)

## Troubleshooting

### "Error: doesn't support update" bei Role Assignment

**Ursache**: Azure Role Assignments können nicht in-place aktualisiert werden.

**Lösung**: 
```bash
# Mit Admin-Account
cd bootstrap
tofu apply  # Lifecycle: create_before_destroy handled automatically
```

### Service Principal hat keine Berechtigung für Subscription-Erstellung

**Symptom**: Function App kann keine Subscriptions erstellen.

**Lösung**: 
```bash
# Mit Admin-Account höhere Berechtigung zuweisen
cd bootstrap
# Edit variables.tf: role_definition_name = "Owner"
tofu apply
```

### Secret ist abgelaufen

**Symptom**: CI/CD Pipeline fails mit "authentication failed".

**Lösung**:
```bash
# Mit Admin-Account neues Secret erstellen
cd bootstrap
# Edit variables.tf: secret_expiration_date = "2027-12-31T23:59:59Z"
tofu apply

# Neues Secret in GitLab hinterlegen
tofu output -raw service_principal_client_secret
# → In GitLab: Settings > CI/CD > Variables > ARM_CLIENT_SECRET
```

## CI/CD Integration

Die **Haupt-Pipeline** (`bin/`) referenziert diesen Bootstrap-State:

```hcl
data "terraform_remote_state" "bootstrap" {
  backend = "azurerm"
  config = {
    key = "camunda-bootstrap.tfstate"
    # ... weitere config
  }
}

# Verwendung
sp_client_id = data.terraform_remote_state.bootstrap.outputs.service_principal_client_id
```

Die CI/CD Pipeline führt **NIEMALS** `tofu apply` in `bootstrap/` aus!

## Best Practices

✅ **DO**:
- Bootstrap State nur mit Admin-Account ändern
- Secret rechtzeitig rotieren (vor Ablauf)
- Principle of Least Privilege beachten
- Änderungen dokumentieren und committen

❌ **DON'T**:
- Service Principal für Bootstrap verwenden
- Secret in Code committen (ist in Terraform State!)
- Owner-Rolle ohne Grund vergeben
- Bootstrap State in CI/CD Pipeline einbinden

## Weitere Informationen

- [Azure CI/CD Governance Best Practices](https://learn.microsoft.com/en-us/devops/operate/governance-cicd)
- [Terraform Service Principal Authentication](https://learn.microsoft.com/en-us/azure/developer/terraform/authenticate-to-azure)
- [Azure RBAC Best Practices](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices)
