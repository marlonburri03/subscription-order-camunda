# External Task Worker – Azure Subscription Automation

Der External Task Worker steuert die Verarbeitung der Subscription Bestellungen. Er läuft als **containerisierte Azure Function** in einer Azure Container Instance und übernimmt zwei zentrale Aufgaben:

1. **Entgegennahme und Validierung** von Bestellanfragen aus dem Frontend
2. **Asynchrone Verarbeitung** von External Tasks aus Camunda (Subscription-Erstellung, E-Mail-Versand)

Diese Architektur folgt dem **External Task Pattern** von Camunda und trennt Prozesslogik (BPMN) sauber von der technischen Ausführung (Python Worker).

> **Technischer Hinweis:** Der Worker verwendet das Azure Functions Programmiermodell (Timer-Trigger, HTTP-Routes) und läuft mit der Functions-Runtime im Container. **Nicht** als klassischer Function App Service. Dadurch bleiben alle Vorteile des Functions-Frameworks erhalten (Trigger-Abstraktionen, Host-Konfiguration), während volle Container-Kontrolle gewährleistet ist.

---

## Architektur-Überblick

```mermaid
flowchart TB
    Frontend["Frontend<br/>(Bestellformular)"]
    Health["Health Check<br/>(GET /health)"]
    
    subgraph Worker["Azure Container Instance (Worker)"]
        direction TB
        SubWorker["Subscription Worker<br/>(Timer: 5s)"]
        EmailWorker["Email Worker<br/>(Timer: 5s)"]
        HealthFunc["Health Function<br/>(HTTP GET)"]
    end
    
    Camunda["Camunda Engine<br/>(BPMN Orchestrierung)"]
    Azure["Azure Management API<br/>(Subscription Erstellung)"]
    SMTP["SMTP Server<br/>(Email-Versand)"]
    
    Frontend -.->|"Form Submit"| Camunda
    Health -->|"Probe"| HealthFunc
    
    SubWorker -->|"fetchAndLock<br/>Topic: create-azure-subscription"| Camunda
    EmailWorker -->|"fetchAndLock<br/>Topic: send-order-received-email"| Camunda
    
    SubWorker -->|"Create Subscription<br/>(Real/Simulation)"| Azure
    SubWorker -->|"Confirmation Email"| SMTP
    EmailWorker -->|"Order Received Email"| SMTP
    
    SubWorker -.->|"complete/fail"| Camunda
    EmailWorker -.->|"complete/fail"| Camunda
    
    style Worker fill:#e3f2fd
    style Camunda fill:#fff3cd
    style Azure fill:#e1f5fe
    style SMTP fill:#f3e5f5
```

**Vorteile dieser Architektur:**
- **Entkopplung:** Camunda orchestriert, Worker führt aus
- **Skalierbar:** Worker kann unabhängig skaliert werden
- **Fehlertoleranz:** Automatische Retries bei Fehlern
- **Transparenz:** Alle Prozessschritte sind in Camunda sichtbar

---

## Hauptkomponenten

### Dateistruktur

```
app/
├── function_app.py          # Hauptanwendung (3 Azure Functions)
├── config.py                # Zentrale Konfiguration (Env Vars)
├── utils.py                 # HTTP Retry + Idempotency Cache
├── services/
│   ├── validators.py        # Input-Validierung (Pflichtfelder, Format)
│   ├── camunda_worker.py    # Camunda External Task Client
│   ├── azure_subscription.py # Azure Subscription Service
│   └── email_service.py     # SMTP Email Templates + Versand
├── Dockerfile               # Container Build (inkl. Functions-Runtime)
├── requirements.txt         # Python Dependencies
└── host.json               # Functions-Runtime-Konfiguration (Timeout, Logging)
```

### Service-Module

| Modul | Zweck | Key Features |
|-------|-------|--------------|
| **validators.py** | Eingabevalidierung | Pflichtfelder, Email-Format, erlaubte Werte |
| **camunda_worker.py** | Camunda-Integration | `fetchAndLock`, `complete`, `fail` mit Retry |
| **azure_subscription.py** | Subscription-Erstellung | Real/Simulation Mode, Tagging, Polling |
| **email_service.py** | Benachrichtigungen | HTML/Text Templates, SMTP-Versand |
| **utils.py** | Hilfsfunktionen | HTTP Retry (exponentiell), Idempotenz-Cache |

---

## Worker-Funktionen

Der Worker besteht aus **drei Azure Functions**:

### 1 Subscription Worker
**Trigger:** Azure Functions Timer (`@app.timer_trigger`, 5s Intervall)  
**Topic:** `create-azure-subscription`

**Aufgaben:**
- Pollt Camunda nach offenen Subscription-Tasks
- Erstellt Azure Subscriptions (Real oder Simulation)
- Wendet Governance-Tags an
- Versendet Bestätigungs-Email
- Markiert Task als `complete` oder `fail`

**Ablauf:**
```mermaid
sequenceDiagram
    participant W as Subscription Worker
    participant C as Camunda Engine
    participant A as Azure API
    participant S as SMTP
    
    loop Every 5 seconds
        W->>C: fetchAndLock("create-azure-subscription")
        C-->>W: Task List (0-10 Tasks)
        
        alt Tasks available
            W->>W: Extract Variables
            W->>A: Create Subscription
            A-->>W: Subscription ID
            W->>S: Send Confirmation Email
            W->>C: complete(taskId, result)
        else No tasks
            W->>W: Wait for next cycle
        end
    end
```

### 2 Order Received Email Worker
**Trigger:** Azure Functions Timer (`@app.timer_trigger`, 5s Intervall)  
**Topic:** `send-order-received-email`

**Aufgaben:**
- Pollt Camunda nach offenen Email-Tasks
- Versendet "Bestellung eingegangen" Benachrichtigung
- Bestätigt Empfang an Besteller

### 3 Health Check Function
**Trigger:** Azure Functions HTTP (`@app.route`, GET `/health`)  
**Auth:** Anonymous (für Liveness/Readiness Probes)

**Aufgaben:**
- Prüft Camunda-Erreichbarkeit
- Gibt Worker-Status zurück
- Wird von Azure für Liveness/Readiness verwendet

---

## Ablauf: Subscription-Bestellung

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant F as Frontend
    participant C as Camunda
    participant W as Worker
    participant A as Azure
    participant M as Mailbox
    
    U->>F: Submit Order Form
    F->>F: Client-Side Validation
    F->>C: POST /process-definition/key/.../start
    C->>C: Start BPMN Process
    C-->>F: Process Instance ID
    F-->>U: "Order Submitted"
    
    Note over C: BPMN Step: Send Order Received Email
    C->>C: Create External Task<br/>(send-order-received-email)
    
    W->>C: fetchAndLock (Email Worker)
    C-->>W: Task: send-order-received-email
    W->>M: SMTP: Order Received Email
    W->>C: complete(taskId)
    
    Note over C: BPMN Step: Manual Approval
    C->>C: Wait for User Task
    
    Note over C: Approval granted
    C->>C: Create External Task<br/>(create-azure-subscription)
    
    W->>C: fetchAndLock (Subscription Worker)
    C-->>W: Task: create-azure-subscription
    W->>A: Create Subscription + Tags
    A-->>W: Subscription ID
    W->>M: SMTP: Confirmation Email
    W->>C: complete(taskId, result)
    
    C->>C: End Process
```

**Zeitlicher Ablauf:**
1. **Sofort:** Order Received Email (innerhalb von ~5-10s)
2. **Manuell:** Genehmigung durch Cloud-Team
3. **Nach Genehmigung:** Subscription-Erstellung + Confirmation Email (~10-20s)

---

## Konfiguration

Alle Konfigurationen erfolgen über **Umgebungsvariablen** (siehe `config.py`). Die Umgebungsvariablen sind alles werte die als Gitlab Secret oder Variable definiert sind:

### Camunda
```bash
CAMUNDA_URL=http://camunda-instance:8080/engine-rest
```

### Azure Credentials
```bash
AZURE_SUBSCRIPTION_ID=00000000-0000-0000-0000-000000000012
AZURE_TENANT_ID=00000000-0000-0000-0000-000000000011
AZURE_CLIENT_ID=00000000-0000-0000-0000-000000000014
AZURE_CLIENT_SECRET=<secret>
AZURE_MANAGEMENT_GROUP_ID=/providers/Microsoft.Management/managementGroups/mg-root
```

### SMTP (Email-Versand)
```bash
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=you@example.com
SMTP_PASS=<password>
MAIL_FROM=you@example.com
```

---

## Deployment

### Voraussetzungen
- Azure Container Registry (ACR)
- Azure Container Instance (ACI)
- Camunda Platform 7.23
- SMTP-Server (z.B. Gmail/Office365)

### Container-Build
Das Dockerfile installiert die **Azure Functions Core Tools** und die Python Functions Runtime:
```dockerfile
# Base Image mit Functions Runtime
FROM mcr.microsoft.com/azure-functions/python:4-python3.11

# Worker-Code + Dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . /home/site/wwwroot
```

### Deployment via Terraform
Siehe `infra/modules/container/` für die vollständige IaC-Definition.

**Key Features:**
- Container läuft mit Functions-Runtime (nicht Function App Service)
- Managed Identity für ACR-Pull
- Azure Key Vault für Secrets
- Private VNet Integration
- Health Probes auf `/health`

---

## Fehlerbehandlung & Retries

### Automatische Retries

**HTTP Requests (utils.py):**
- Status Codes: 429, 500, 502, 503, 504
- Exponentieller Backoff: 1s → 2s → 4s
- Max 3 Retries

**External Tasks:**
- Bei Fehler: `fail(taskId, errorMsg, retries=3)`
- Camunda versucht Task automatisch erneut
- Retry Timeout: exponentiell steigend

### Idempotenz

**Problem:** Doppelte Requests bei Netzwerkfehlern  
**Lösung:** In-Memory Cache (SHA256 Hash)

```python
# Cache Key: responsible:email:date
key = sha256("John Doe:john@example.com:2026-01-19")
ttl = 3600  # 1 Stunde
```

**Produktionshinweis:** Für Multi-Instance Deployments Azure Table Storage oder Redis verwenden.

---

## Monitoring & Logs

### Logging
```python
import logging
logger = logging.getLogger(__name__)
logger.info("Task completed successfully")
```

**Log Levels:**
- `INFO`: Normaler Ablauf (Task Start, Complete)
- `WARNING`: Nicht-kritische Probleme (SMTP nicht konfiguriert)
- `ERROR`: Fehler mit Stack Trace

### Health Monitoring
Die **containerisierte Functions-Runtime** überwacht (konfiguriert via `host.json`):
- Health Check Interval: 10s
- Health Check Window: 2 Minuten
- Threshold: 6 fehlgeschlagene Checks

---

Nach erfolgreicher Subscription-Erstellung wird eine Bestätigung versendet:

**Klasse:** `send_email()`
**Parameter:**
- recipient: E-Mail-Adresse des Requesters
- subscription_id: Erstellte Subscription-ID
- subscription_name: Name der Subscription
- responsible: Verantwortliche Person

### Authentifizierung gegenüber Camunda

Der Worker authentifiziert sich gegenüber Camunda via HTTP Basic Auth:
- Username: `CAMUNDA_USERNAME` (Environment Variable)
- Password: `CAMUNDA_PASSWORD` (Environment Variable)
- Base URL: `CAMUNDA_URL` (z.B. `http://camunda-dev.northeurope.azurecontainer.io:8080/engine-rest`)

## Abhängigkeiten

Siehe `requirements.txt` für alle installierten Python-Packages. Wichtigste sind:
- `fastapi` oder `flask`: Web-Framework für REST-API
- `requests`: HTTP-Client für Camunda REST API
- `python-dotenv`: Environment Variable Management
- `azure-*`: Azure SDK Libraries

## Deployment

Der Worker wird als Docker Container in Azure Container Instances deployt. Das Image wird gebaut und in die Container Registry gepusht, von wo aus es deployed wird.

Siehe [`infra/modules/container`](../infra/modules/container) für die Terraform-Definition.

## Integration mit Camunda

Der Worker kommuniziert mit Camunda über:
- **REST API**: Prozess-Start, Task-Completion
- **External Task Engine**: Long-Polling via `fetchAndLock`

> [⇧ **Back to main page**](../README.md)