# External Task Worker

Der External Task Worker läuft als eigenständige Container Instance in Azure und bildet das Herzstück des Bestellsystems. Es empfängt Bestellanfragen vom Frontend, validiert die Eingaben, leitet den Prozess an Camunda weiter und führt schliesslich die technische Erstellung von Azure Subscriptions durch. 

Die App wird bewusst getrennt vom Camunda Container betrieben und funktioniert nach dem External Task Worker Pattern um eine klare Entkopplung zu erreichen. 

Camunda übernimmt ausschliesslich die Modellierung und Orchestrierung des Prozesses, während der Worker die eigentliche Business- und Integrationslogik ausführt. Dadurch kann der Worker unabhängig versioniert, getestet und deployt werden, ohne dass am BPMN-Modell laufend Anpassungen nötig sind.

## Zentrale Aufgaben

Der Worker erfüllt **zwei zentrale Aufgaben**:

### 1. REST-Endpunkt für Bestellformular

Stellt einen REST-Endpunkt (`POST /api/start_process`) bereit, über den die Daten aus dem Bestellformular entgegengenommen werden. Diese Eingaben werden serverseitig validiert und anschliessend genutzt, um den BPMN-Prozess in Camunda zu starten.

**Validation vor Prozessstart:**
- Klasse: `SubscriptionInputValidator`
- Prüft: Pflichtfelder vorhanden?
- Prüft: Email-Format gültig?
- Prüft: subscriptionType in [devtest, production, training, poc]?
- Prüft: environments in [dev, test, staging, production]?
- Prüft: termsAgreed=true?
- **Workload wird intern abgeleitet:** "Production" wenn environments "Production" enthält, sonst "DevTest"

**Idempotenz & Caching:**
- Duplikate werden erkannt via `_generate_idempotency_key()` (SHA256 Hash: responsible + email + date)
- Erfolgreiche Responses werden 1 Stunde gecacht
- Verhindert doppelte Prozessinstanzen bei Retry-Szenarien

### 2. External Task Polling Loop

Ein permanenter Polling-Loop (Timer Trigger), der etwa alle 5 Sekunden über `fetchAndLock` nach offenen External Tasks mit dem Topic `create-azure-subscription` sucht, diese für 60 Sekunden sperrt und verarbeitet.

**Ablauf:**
1. Poll Camunda External Task Engine (fetchAndLock)
2. Feche alle Tasks mit Topic `create-azure-subscription`
3. Lock jeden Task für 60 Sekunden
4. Validiere Input-Variablen (subscriptionName, responsible, email, etc.)
5. Erstelle Azure Subscription (Simulation oder Real Mode)
6. Setze Ergebnisvariablen (subscriptionId, createdAt, responsibleEmail)
7. Complete oder Fail den Task mit Retries

**Implementierung:**
- Klasse: `CamundaExternalTaskWorker`
- Methode: `fetch_and_lock()` – asynchrones Polling
- Max Tasks pro Polling: 10
- Automatische Retry-Logik bei Fehlern

## Implementierungsdetails

### Fehlerbehandlung & Retry-Logik

Bei Fehlern gibt der External Task den Status `fail` mit Retries und Backoff zurück, damit Camunda den Task später erneut versuchen kann. Dadurch wird Ausfallsicherheit und automatische Wiederholung ermöglicht.

**Retry-Mechanismus:**
- Klasse: `Retry` (urllib3)
- Automatic retry auf Status: 429, 500, 502, 503, 504
- Backoff-Faktor: 1s, 2s, 4s (exponentiell)
- Max Retries: 3 (konfigurierbar)

### Azure Subscription Service

Die `AzureSubscriptionService` Klasse verwaltet die Erstellung von Azure Subscriptions:

**Simulation Mode:**
- Generiert eine Fake-Subscription-ID: `sub-sim-{timestamp}`
- Simuliert kurze Verarbeitungszeit (2s)
- Setzt alle Ergebnisvariablen korrekt
- Task wird als erfolgreich markiert
- **Verwendung:** Testing, Prototyping, kostenlos

**Real Mode:**
- Authentifiziert sich via `ClientSecretCredential` oder `DefaultAzureCredential`
- Ruft Azure Management API auf (`/providers/Microsoft.Subscription/aliases/{alias_name}`)
- Erstellt echte Subscription mit Billing-Scope
- Weist zur Management Group zu
- **Governance-Tags anwenden:**
  - `Responsible`: Verantwortliche Person
  - `ResponsibleEmail`: E-Mail für Benachrichtigungen
  - `OrgUnit`: Organisationseinheit
  - `CostCenter`: Kostenstelle für Billing
  - `Environments`: Ausgewählte Umgebungen
  - `CreatedBy`: "Camunda-Automation"
  - `CreatedDate`: Timestamp der Erstellung
- **Provisionierungs-Polling:**
  - Wartet auf Subscription-State = "Enabled"
  - Exponential Backoff: 10s, 20s, 40s, 80s, 160s
  - Max 5 Retries vor Timeout

### Idempotenz & Caching

Verhindert doppelte Prozessinstanzen bei Netzwerkfehlern oder Retries:
- **Cache-Key:** SHA256 Hash von `responsible:email:date`
- **TTL:** 1 Stunde (3600 Sekunden)
- **Speicherung:** In-Memory-Dictionary `_idempotency_cache`
- **Production-Hinweis:** Für produktive Umgebungen sollte Azure Table Storage oder Redis verwendet werden

### Email-Benachrichtigungen

Nach erfolgreicher Subscription-Erstellung wird eine Bestätigung versendet:

**Klasse:** `send_email()`
**Parameter:**
- recipient: E-Mail-Adresse des Requesters
- subscription_id: Erstellte Subscription-ID
- subscription_name: Name der Subscription
- responsible: Verantwortliche Person

**Konfiguration (Environment Variables):**
```bash
SMTP_HOST=smtp.gmail.com          # SMTP-Server
SMTP_PORT=587                     # Port (TLS)
SMTP_USER=your-email@gmail.com    # Absender
SMTP_PASS=your-app-password       # App-spezifisches Passwort
MAIL_FROM=noreply@company.com     # Absender-Adresse
```

**Fallback:** Wenn Email-Versand fehlschlägt, wird die Subscription trotzdem als erfolgreich marked (kein Task Failure)

### Authentifizierung gegenüber Camunda

Der Worker authentifiziert sich gegenüber Camunda via HTTP Basic Auth:
- Username: `CAMUNDA_USERNAME` (Environment Variable)
- Password: `CAMUNDA_PASSWORD` (Environment Variable)
- Base URL: `CAMUNDA_URL` (z.B. `http://camunda-dev.northeurope.azurecontainer.io:8080/engine-rest`)

**Fallback:**
- Wenn keine Credentials vorhanden, wird versucht, anonym zu verbinden (funktioniert nur, wenn Camunda keine Auth erzwingt)

## Dateistruktur

```
app/
├── function_app.py               # Hauptapplication (Azure Functions / FastAPI)
├── requirements.txt              # Python Dependencies
├── Dockerfile                    # Docker Image für Worker
├── __pycache__/                  # Python Cache
└── README.md                     # Diese Datei
```

## Abhängigkeiten

Siehe `requirements.txt` für alle installierten Python-Packages. Wichtigste sind:
- `fastapi` oder `flask`: Web-Framework für REST-API
- `requests`: HTTP-Client für Camunda REST API
- `python-dotenv`: Environment Variable Management
- `azure-*`: Azure SDK Libraries (falls verwendet)

## Deployment

Der Worker wird als Docker Container in Azure Container Instances deployt. Das Image wird gebaut und in die Container Registry gepusht, von wo aus es deployed wird.

Siehe [`infra/modules/container`](../infra/modules/container) für die Terraform-Definition.

## Integration mit Camunda

Der Worker kommuniziert mit Camunda über:
- **REST API**: Prozess-Start, Task-Completion
- **External Task Engine**: Long-Polling via `fetchAndLock`

Siehe auch: [Prozessmodellierung (5.3)](../processes/README.md)

> [⇧ **Back to main page**](../README.md)