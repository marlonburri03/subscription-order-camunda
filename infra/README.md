# Terraform Infrastruktur in Azure

## Übersicht

Diese Terraform-Konfiguration automatisiert die Bereitstellung der kompletten Azure-Infrastruktur für das Subscription-Bestellsystem mit Camunda als Process Engine. Das System wurde nach Cloud-Best-Practices entworfen und nutzt moderne Azure Services für hohe Verfügbarkeit, Sicherheit und Skalierbarkeit.

### Architektur

![Big_Picture_new](../img/Big_Picture_new.png)

*Architekturübersicht der Camunda-Infrastruktur in Azure*

---

## Dateistruktur und Design

Die Terraform-Konfiguration folgt dem Modularen Best Practices für IaC Lösungen. Jedes Modul hat eine klar abgegrenzte Verantwortung (Single Responsibility), kann in anderen Projekten wiederverwendet und isoliert getestet werden. Neue Features lassen sich einfach durch zusätzliche Module ergänzen, ohne bestehende Bausteine zu verkomplizieren. Die Struktur bleibt dadurch übersichtlich und lesbar, und Abhängigkeiten zwischen Ressourcen sind explizit definiert, was Wartung und Weiterentwicklung stark vereinfacht.

### Struktur

```
infra/
├── main.tf                 # Ruft Module auf, definiert Abhängigkeiten
├── variables.tf            # Input-Variablen deklarieren
├── terraform.tfvars        # Konkrete Werte für Entwicklung
├── outputs.tf              # Output-Variablen für Integration mit anderen Systemen
├── providers.tf            # Azure Provider Konfiguration
├── README.md               # Dokumentation
│
└── modules/                # Wiederverwendbare Bausteine
    ├── resource_group/     # RG mit Tags und Naming-Convention
    ├── vnet/               # VNet + Subnets + Delegations
    ├── container/          # ACR + ACI + Umgebungsvariablen
    ├── postgres/           # PostgreSQL Flexible Server + Firewall
    ├── private_dns/        # Private DNS Zone (nur für Private IP)
    ├── key_vault/          # Key Vault + Access Policies + Secrets Management
    ├── role_assignment/    # RBAC - Rollen für Managed Identity
    └── web_app/            # (Für zukünftige Frontend-Komponenten)
```

---

## Erstellte Resourcen

### Resource Group

**Zentrale Verwaltungseinheit für alle Azure-Ressourcen**

- **Name**: `rg-camunda-dev-ne-01`
- **Region**: North Europe (northeurope)
- **Zweck**: Logischer Container für Abrechnung, Verwaltung und RBAC

### Virtual Network (VNet) & Subnets
**Isoliertes privates Netzwerk für sichere Kommunikation (optional)**

**Hinweis**: Die aktuelle Konfiguration nutzt **öffentliche IPs** für den Container. Das VNet ist daher optional und wird nur erstellt, falls später Private IPs benötigt werden.

- **VNet-Name**: `vnet-camunda-dev-ne-01`
- **Adressraum**: `10.20.7.0/24` (256 verfügbare IPs)

#### ACI-Subnet
- **Name**: `subnet-aci`
- **CIDR**: `10.20.7.0/26` (64 IPs)
- **Spezialisierung**: Delegation für Azure Container Instances
- **Zweck**: Für Private-IP Deployments (aktuell nicht aktiv)

#### Default-Subnet
- **Name**: `subnet-default`
- **CIDR**: `10.20.7.64/26` (64 IPs)
- **Zweck**: Reserviert für zukünftige Services

#### Nutzung in der aktuellen Konfiguration:
- Container hat **öffentliche IP**: `camunda-dev-marlob.northeurope.azurecontainer.io`
- VNet Peering: **nicht nötig**
- Private DNS Zone: **nicht nötig**
- Application Gateway: **nicht nötig**

### Container Registry
**Private Speicher für Docker-Images**

- **Name**: `acrCamundaDev01`
- **SKU**: Basic
- **Admin-Zugriff**: Aktiviert für automatische Image Pulls
- **Login Server**: `acrCamundaDev01.azurecr.io`

#### Authentifizierung & Zugriff:
1. **Container Instance**: Nutzt Managed Identity mit `AcrPull`-Rolle
2. **GitLab CI/CD**: Service Principal mit `AcrPush`-Berechtigung
   - Ermöglicht automatisches Image-Deployment
   - Credentials in Key Vault gespeichert

### Container Instance (Camunda)
**Hauptanwendung - Process Engine mit öffentlichem Zugriff**

- **Name**: `camunda-container`
- **Image**: `camunda-platform:latest` (aus Container Registry)
- **Betriebssystem**: Linux
- **Ressourcen**: 
  - CPU: 1.0 vCore
  - Speicher: 1.5 GB RAM
- **Port**: 8080 (HTTP Frontend + Cockpit UI)
- **IP-Adresstyp**: Public (öffentlich im Internet erreichbar)
- **Zugriff**: `http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/frontend/`

#### Container-Konfiguration:
- **Managed Identity**: `aci-identity-camunda`
  - Authentifizierung zur Container Registry (AcrPull)
- **Umgebungsvariablen**:
  - Automatische PostgreSQL-Verbindungsdaten
  - Admin-Credentials aus Key Vault
- **Neustart-Verhalten**: Restart Policy für hohe Verfügbarkeit

### PostgreSQL Flexible Server
**Verwaltete Datenbank für Camunda-Prozessdaten**

- **Name**: `psql-camunda-dev-ne-01`
- **Version**: PostgreSQL 15 (Long-term Support)
- **SKU**: Standard_B1ms (Burst-fähig)
- **Zone**: 1 (Einzelne Verfügbarkeitszone, ausreichend für Dev)
- **Speicher**: 32 GB

#### Datenbank:
- **Name**: `camunda`
- **Charset**: UTF-8
- **Collation**: en_US.utf8

#### Authentifizierung:
- **Admin-Benutzer**: `camundaadmin`
- **Passwort**: Von GitLab CI/CD-Variablen bereitgestellt

#### Firewall und Sicherheit:
- **Azure Services Firewall-Regel**: Automatisch aktiviert
  - Erlaubt Zugriff von allen Azure Services (0.0.0.0/0 für Azure)
  - Notwendig für Container Instance Zugriff
- **Automatisches Backup**: Täglich, 7-Tage-Aufbewahrung
- **Patch-Management**: Automatisch durch Azure

#### Besonderheiten:
- **Managed Service**: Keine manuelle Serveradministration
- **Skalierbarkeit**: SKU kann hochgestuft werden (B1ms → M oder L)
- **Hochverfügbarkeit**: Optional konfigurierbar

### Managed Identity
**Sichere Service-zu-Service-Authentifizierung ohne Passwörter**

- **Name**: `aci-identity-camunda`
- **Zweck**: Container authentifiziert sich bei Container Registry

#### Rollen:
- **AcrPull**: Darf Images von Container Registry pullen
- **Key Vault Reader**: Zugriff auf Secrets (Umgebungsvariablen)

#### Vorteil:
- Keine API-Keys oder Passwörter nötig
- Credentials nie in Konfigurationen/Logs sichtbar
- Automatischer Token-Refresh durch Azure

### Private DNS Zone
**Stabile interne Namensauflösung (nur für Private IP)**

- **Zone-Name**: `camunda.internal`
- **Status**: Wird nur erstellt, wenn `container_ip_address_type = "Private"`
- **Aktueller Status**: NICHT AKTIV (Public IP konfiguriert)

Diese Zone ist nur nötig, wenn die Container Instance auf Private IP umgestellt wird. In diesem Fall würde sie die DNS-Auflösung `app.camunda.internal` → Container-IP bereitstellen.

### Azure Key Vault
**Zentrale Verwaltung aller sensiblen Daten**

- **Name**: `kv-camunda-dev-ne-01`
- **SKU**: Standard
- **Soft-Delete**: 90 Tage

#### Netzwerk-Konfiguration:
- **Public Access**: Aktiviert (für GitLab.com Runner erforderlich)
- **Network ACLs**:
  - Default Action: Allow (offenes Internet)
  - Bypass: AzureServices (Azure-Services können zugreifen)
  - Allowed Subnets:
    - ACI-Subnet (Container kann Secrets abrufen)
    - Default-Subnet (für zukünftige Services)

#### Gespeicherte Secrets:
1. **Service Principal Credentials** (von Bootstrap):
   - `sp-client-id`: Application ID
   - `sp-client-secret`: Client Secret
   - `sp-tenant-id`: Tenant ID
2. **Datenbank-Credentials**:
   - `postgres-admin-password`: PostgreSQL Admin-Passwort
3. **Camunda-Credentials**:
   - `camunda-admin-password`: Camunda Admin-Passwort
4. **Enterprise-Integration**:
   - `enrollment-account-id`: Azure EA Enrollment Account (wenn benötigt)

#### Access Policies:
1. **Terraform/Deployment**: Get, List, Set, Delete, Recover, Backup, Restore, Purge
2. **ACI-Identity** (Container): Get, List
3. **Service Principal** (GitLab CI/CD): Get, List

### Role Assignments (Azure RBAC)
**Rollenbasierte Zugriffskontrolle**

- **AcrPull** → Managed Identity (`aci-identity-camunda`)
  - **Zweck**: Container darf Images pullen
  
- **AcrPush** → Service Principal (GitLab)
  - **Zweck**: CI/CD kann neue Images pushen

---

## Deployment-Abhängigkeiten

Die Terraform-Module werden in folgender Reihenfolge deployed:

```
Resource Group
    ├─ VNet (hängt ab von: Resource Group)
    │   ├─ PostgreSQL (hängt ab von: VNet)
    │   │   └─ Container (hängt ab von: VNet + PostgreSQL)
    │   │       ├─ Private DNS Zone (nur bei Private IP)
    │   │       └─ Role Assignments
    │   └─ Key Vault (hängt ab von: VNet)
    │       └─ Access Policies
    │
    └─ Managed Identity (hängt ab von: Resource Group)
        └─ Container Registry
```

Diese Abhängigkeiten werden durch `depends_on` Direktiven in `main.tf` erzwungen.

---

## Externe Integration - Connectivity Repository

### Wichtig: Aktuell NICHT NÖTIG

Die aktuelle Konfiguration (Public IP) benötigt **KEIN** VNet Peering, keine Private DNS Zone und keinen Application Gateway.

Falls später zu **Private IP** gewechselt wird, müssten im Connectivity-Repository folgende Ressourcen hinzugefügt werden.

---

## Wichtige Konfigurationen

### Umgebungsvariablen (Container)

Folgende Variablen werden automatisch an den Camunda-Container übergeben:

```bash
CAMUNDA_DB_DRIVER=org.postgresql.Driver
CAMUNDA_DB_URL=jdbc:postgresql://[POSTGRES_FQDN]:5432/camunda
CAMUNDA_DB_USERNAME=camundaadmin
CAMUNDA_DB_PASSWORD=[aus Key Vault]
CAMUNDA_BPM_DATABASE_SCHEMA_UPDATE=true
CAMUNDA_BPM_JOB_EXECUTION_ENABLED=true
CAMUNDA_BPM_AUTHORIZATION_ENABLED=true
```

### PostgreSQL Firewall

**Standardregel**: `allow-azure-services`
- Start-IP: 0.0.0.0
- End-IP: 0.0.0.0
- Erlaubt: Alle Azure Services

> [⇧ **Back to main page**](../README.md)