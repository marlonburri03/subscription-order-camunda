# 5.4 External Task Worker: Standalone Python Application

> 📍 **Navigation**: [← Hauptdokumentation](../README.md) · [Umsetzung](../README.md#5-umsetzung) · [5.3.5 Worker API](../README.md#535-worker-api)

Der External Task Worker läuft als eigenständige Container Instance in Azure und bildet das technische Rückgrat der Prozessausführung. Er wird bewusst getrennt vom Camunda Container betrieben, um eine klare Entkopplung zu erreichen. 

Camunda übernimmt ausschliesslich die Modellierung und Orchestrierung des Prozesses, während der Worker die eigentliche Business- und Integrationslogik ausführt. Dadurch kann der Worker unabhängig versioniert, getestet und deployt werden, ohne dass am BPMN-Modell laufend Anpassungen nötig sind.

## Zentrale Aufgaben

Der Worker erfüllt zwei zentrale Aufgaben:

### 1. REST-Endpunkt für Bestellformular

Stellt einen REST-Endpunkt (`POST /api/start_process`) bereit, über den die Daten aus dem Bestellformular entgegengenommen werden. Diese Eingaben werden serverseitig validiert und anschliessend genutzt, um den BPMN-Prozess in Camunda zu starten.

**Beispiel Request:**
```json
POST /api/start_process
{
  "responsible": "Max Mustermann",
  "institute": "IT-Abteilung",
  "costcenter": "CC-2025-001",
  "purpose": "Testing",
  "environment": "DEV"
}
```

**Validierung:**
- Pflichtfelder vorhanden?
- Kostenstelle gültig?
- Institut in Datenbank?
- Sonstige Geschäftsregeln erfüllt?

### 2. External Task Polling Loop

Ein permanenter Polling-Loop, der etwa alle fünf Sekunden über `fetchAndLock` nach offenen External Tasks mit dem Topic `create-azure-subscription` sucht, diese für 60 Sekunden sperrt und verarbeitet.

**Ablauf:**
1. Poll Camunda External Task Engine
2. Feche alle Tasks mit Topic `create-azure-subscription`
3. Lock jeden Task für 60 Sekunden
4. Validiere Input-Variablen
5. Führe Subscription-Erstellung durch (Simulation oder Real)
6. Setze Ergebnisvariablen
7. Complete oder Fail den Task

## Implementierungsdetails

### Fehlerbehandlung

Bei Fehlern gibt der External Task den Status `fail` mit Retries und Backoff zurück, damit Camunda den Task später erneut versuchen kann. Dadurch wird Ausfallsicherheit und automatische Wiederholung ermöglicht.

### Simulation Mode

Standardmässig läuft der Worker im Simulation Mode, da der Service Principal nicht die notwendigen Berechtigungen für Azure Subscriptions hat. Im echten Betrieb kann dies durch eine Umgebungsvariable oder Config-Flag aktiviert werden.

**Simulation:**
- Generiert eine Fake-Subscription-ID
- Simuliert kurze Verarbeitungszeit
- Setzt alle Ergebnisvariablen korrekt
- Task wird als erfolgreich markiert

**Real Mode (zukünftig):**
- Ruft Azure REST API auf
- Erstellt echte Subscription
- Weist Tags zu (responsible, orgunit, costcenter, etc.)
- Handhabt Azure-spezifische Fehler

### Authentifizierung gegenüber Camunda

Der Worker authentifiziert sich gegenüber Camunda via:
- HTTP Basic Auth oder
- OAuth2 (wenn konfiguriert)

Die Zugangsdaten werden über Umgebungsvariablen bereitgestellt:
```bash
CAMUNDA_URL=http://app.camunda.internal:8080
CAMUNDA_USERNAME=camunda
CAMUNDA_PASSWORD=***
```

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
