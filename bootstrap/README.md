# Bootstrap – Service Principal Setup

Einmaliger Terraform-Run, der den Service Principal für die gesamte Pipeline anlegt. Ziel: minimale, klar abgegrenzte Rechte und ein separater State, der nur von Admins verwaltet wird.

---

## Architektur auf einen Blick

```mermaid
flowchart LR
	Admin["Admin<br/>az login"] --> Init["tofu init/plan/apply"]
	Init --> App["Azure AD Application"]
	App --> SP["Service Principal"]
	SP --> Secret["Client Secret (expires 2026-12-31)"]
	SP --> MGRole["Role: Contributor<br/>Mgmt Subscription"]
	SP --> StateRole["Role: Storage Blob Data Contributor<br/>State Storage"]
	SP --> TargetRole["Role: Contributor<br/>Target Subscription"]
	SP --> UAA["Role: User Access Administrator<br/>Target Subscription"]
	Outputs["Outputs (ID, Secret, Tenant)"] --> GitLab["GitLab CI/CD Secrets"]
	SP --> Outputs
	style Outputs fill:#e8f5e9
	style SP fill:#e3f2fd
```

**Prinzipien:**
- Admin führt einmalig aus → volle Kontrolle über Berechtigungen.
- Service Principal hat nur die minimal nötigen Rollen (kein Owner).
- Bootstrap-State bleibt getrennt; CI/CD sieht ihn nicht.

---

## Struktur

| Datei/Ordner | Zweck |
|--------------|-------|
| `backend.tf` | Backend auf Azure Blob Storage (fester Key `camunda-bootstrap.tfstate`). |
| `main.tf` | Provider-Setup + Modulaufruf für Service Principal. |
| `variables.tf` | Benötigte Eingangsvariablen. |
| `terraform.tfvars` | Zentrale Variablen. |
| `modules/service_principal` | Erstellt App, SP, Secret, Rollen (Mgmt + Target + State). |
| `outputs.tf` | Liefert Client ID, Secret, Tenant/Object IDs für GitLab Secrets. |

---

## Rollen & Rechte

| Scope | Rolle | Grund |
|-------|-------|-------|
| Management Subscription | `Contributor` | Falls Ressourcen dort nötig werden. |
| Management Subscription (State) | `Storage Blob Data Contributor` | Zugriff auf Terraform-State-Container. |
| Target Subscription (Camunda-Dev) | `Contributor` | Infrastruktur bereitstellen. |
| Target Subscription (Camunda-Dev) | `User Access Administrator` | RBAC-Zuweisungen für Managed Identities (z. B. ACR Pull). |

---

## Ausführung (einmalig, lokal, Admin)

1) **Login als Admin**
```bash
az login
az account set --subscription 00000000-0000-0000-0000-000000000013  # Mgmt-Sub
```

2) **Bootstrap laufen lassen**
```bash
cd bootstrap
tofu init
tofu plan
tofu apply
```

3) **Outputs für GitLab Secrets**
```bash
tofu output service_principal_client_id
tofu output -raw service_principal_client_secret
tofu output service_principal_tenant_id
```

> Hinweis: Secret läuft am 31.12.2026 ab, rechtzeitig erneuern.

---

## Outputs

| Output | Verwendung |
|--------|------------|
| `service_principal_client_id` | In GitLab als `ARM_CLIENT_ID`. |
| `service_principal_client_secret` | In GitLab als `ARM_CLIENT_SECRET` (sensitiv). |
| `service_principal_tenant_id` | In GitLab als `ARM_TENANT_ID`. |
| `service_principal_object_id` | Referenz für weitere RBAC-Zuweisungen. |
| `service_principal_application_id` | Alias für Client ID. |
| `service_principal_display_name` | Lesbarer Name. |

---

## Terraform State

- **Storage Account:** `sttfstatene01`
- **Resource Group:** `rg-tfstate-prod-ne-01`
- **Container:** `cnt-camunda-dev-ne-01`
- **Key:** `camunda-bootstrap.tfstate`

State ist bewusst getrennt vom Main-State und bleibt in Verantwortung der Admin-Accounts.

> [⇧ **Back to main page**](../README.md)