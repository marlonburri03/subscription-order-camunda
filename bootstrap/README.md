# Bootstrap - Service Principal Setup

Dieser Ordner enthält den Code für den ersten Schritt der gesamten Deployment-Lösung. Beim Ausführen wird einen Service Principals erstellt, der später von der GitLab CI/CD Pipeline für das automatisierte Deployment genutzt wird.

## Warum wird das gebraucht?

Damit über die GitLab CI/CD Pipeline Ressourcen in Azure erstellt und verwaltet werden können, wird ein **Service Principal** (technischer Benutzer) verwendet. Dieser Service Principal erhält **genau die Berechtigungen**, die für das Deployment notwendig sind, nicht mehr und nicht weniger.

Dieses Vorgehen stellt sicher, dass die Pipeline nicht mit überhöhten Rechten ausgeführt wird und dass Änderungen an der Pipeline nicht zu einer ungewollten Rechteausweitung führen können. Zusätzlich wird verhindert, dass sich der Service Principal selbst weitere Berechtigungen erteilen kann.

Der dafür notwendige **Bootstrap-Schritt** wird **einmalig lokal** mit einem Admin-Account ausgeführt, der mindestens die Rolle **User Access Administrator** auf der entsprechenden Subscription besitzt. Dabei wird der Service Principal erstellt und korrekt berechtigt.

Nach diesem initialen Setup kann die CI/CD Pipeline **eigenständig** mit dem Service Principal arbeiten, ohne dass Admins bei jedem Deployment eingreifen müssen.

⚠️ **Wichtig:** Dieser Terraform State wird **NUR lokal von Admins** verwaltet. Die GitLab CI/CD Pipeline hat darauf keinen Zugriff!

## Was wird erstellt?

Der Bootstrap-Code erstellt:

1. **Azure AD Application** ("camunda-subscription-creator")
2. **Service Principal** mit zugehörigem Client Secret (läuft bis 31.12.2026)
3. **Role Assignments** für die notwendigen Berechtigungen

### Berechtigungen im Detail

Der Service Principal bekommt folgende Rollen:

**Auf Management Subscription** (`00000000-0000-0000-0000-000000000013`):
- **Contributor**: Um bei Bedarf Ressourcen zu verwalten
- **Storage Blob Data Contributor**: Um den Terraform State in Azure Blob Storage zu lesen/schreiben

**Auf Target Subscription - Camunda-Dev** (`00000000-0000-0000-0000-000000000012`):
- **Contributor**: Um die gesamte Infrastruktur (VNet, Container, etc.) zu erstellen
- **User Access Administrator**: Um Managed Identities Berechtigungen zu geben (z.B. ACR Pull)

Das ist das absolute Minimum an Rechten, um die Infrastruktur automatisiert deployen zu können.

## Sicherheitskonzept

Die Idee dahinter ist simpel:

- **Admin erstellt Service Principal einmalig** → Hat volle Kontrolle über Berechtigungen
- **Service Principal hat nur die nötigsten Rechte** → Kann sich nicht selbst mehr Rechte geben
- **GitLab nutzt Service Principal** → Automatisierung ohne Admin-Eingriff
- **Zwei getrennte Terraform States** → Bootstrap-State bleibt unter Admin-Kontrolle

Das verhindert, dass GitLab-Nutzer durch Änderungen an der Pipeline plötzlich Owner-Rechte bekommen könnten.

## Wie führt man das aus?

Folgende Schritte macht man **einmalig** am Anfang. Dafür wird ein Admin-Account mit mindestens **User Access Administrator** Berechtigung auf beiden Subscriptions benötigt.

### Schritt 1: Mit Admin-Account anmelden

```bash
# Login als Admin (NICHT als Service Principal!)
az login

# Auf die richtige Subscription wechseln (Management Subscription)
az account set --subscription 00000000-0000-0000-0000-000000000013
```

### Schritt 2: Bootstrap ausführen

```bash
cd bootstrap

# Backend initialisieren (zeigt auf Azure Blob Storage)
tofu init

# Prüfen was erstellt wird
tofu plan

# Service Principal erstellen
tofu apply
```

Terraform erstellt jetzt:
- Die Azure AD Application
- Den Service Principal
- Das Client Secret
- Alle Role Assignments

Das dauert ca. 1-2 Minuten.

### Schritt 3: Credentials für GitLab holen

Nach dem Apply kannst du die wichtigen Werte auslesen:

```bash
# Client ID (brauchst du für GitLab)
tofu output service_principal_client_id

# Client Secret (ACHTUNG: Sensitiv!)
tofu output -raw service_principal_client_secret

# Tenant ID
tofu output service_principal_tenant_id
```

## Wo liegt der Terraform State?

Der Bootstrap-State liegt in Azure:

- **Storage Account:** `sttfstatene01`
- **Resource Group:** `rg-tfstate-prod-ne-01`
- **Container:** `cnt-camunda-dev-ne-01`
- **State File:** `camunda-bootstrap.tfstate`

Dieser State ist **komplett getrennt** vom Hauptinfrastruktur-State (`camunda-marlob.tfstate`). Das ist Absicht, so kann die CI/CD Pipeline den Bootstrap-State nicht anfassen.

> [⇧ **Back to main page**](../README.md)