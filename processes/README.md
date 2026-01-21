# Prozessmodellierung mit BPMN und Camunda

Der Bestellprozess wurde nach dem BPMN 2.0 Standard modelliert und nutzt das External Task Pattern, um den Prozess von der technischen Ausführung zu trennen. Ziel ist es, ein stabiles und verständliches Prozessmodell zu haben, das sich nur selten ändert, während die technische Logik im Worker-Container weiterentwickelt und unabhängig deployt werden kann. 

Der BPMN Prozess wurde schrittweise aufgebaut und entsprechend deployed. Der Fokus lag dabei darauf, dass der Prozess schlussendlich funktioniert. Im Verlauf der Umsetzung zeigte sich, dass der initial modellierte Prozess nicht ganz realistisch war und vor allem für den Bestellprozess nicht optimal passte.

## External Task Pattern

Im Prozessmodell ist der Service Task `Create Azure Subscription` als External Task mit dem Topic `create-azure-subscription` definiert. Sobald der Task im Prozess erreicht wird, legt Camunda dafür einen offenen External Task an. Die Python‑Funktion im Worker‑Container prüft alle 5 Sekunden mit `fetchAndLock`, ob ein Task mit dem Topic `create-azure-subscription` ansteht. 

Der Worker bemerkt neue Aufgaben damit nicht per Push, sondern durch zyklisches Polling. Camunda liefert nur Tasks, die gerade anstehen und zum Topic passen. Wenn ein Task mit dem entsprechenden Topic ankommt, extrahiert der Input‑Validator‑Abschnitt in der Python‑Funktion die notwendigen Prozessvariablen, z. B. `subscriptionName`, `responsible`, `orgunit` usw. 

### Simulation vs. Real Mode

Da der Service Principal in Azure nicht die notwendigen Berechtigungen hat, um Azure‑Subscriptions zu erstellen, wurde die Funktion in einen Simulation‑Mode versetzt. Dadurch wird die Erstellung einer Subscription simuliert, ohne effektiv eine zu erstellen. 

Zurück kommt eine Fake‑Subscription‑ID; der Task wird als erfolgreich completed quittiert, und die Ergebnisvariablen (ID, Timestamp und `responsibleEmail`) werden gesetzt, um die Bestätigung an die antragstellende Person zu verschicken. 

Im Real‑Modus, wenn der Service Principal die notwendigen Berechtigungen hat, muss die Funktion mit einem Azure‑Call erweitert werden. Bei Fehlern gibt der External Task den Status fail mit Retries und Backoff zurück, damit Camunda den Task später erneut versuchen kann.

## Eckpunkte der Prozessdefinition

- **Prozess-Key**: `SubscriptionOrderProcess`
- **BPMN-Datei**: [`processes/Subscription_Order_Process_Final.bpmn`](Subscription_Order_Process_Final.bpmn)
- **Externer Task**: 
  - Topic: `create-azure-subscription`
  - Verarbeitet vom: Python-Worker (Azure Container Instance)
  - Poll-Intervall: ~5 Sekunden
  - Lock-Duration: 60 Sekunden

## API-Integration

### Bestellformular & Frontend

Das im Camunda-Container (Tomcat) gehostete Frontend sammelt die Formulardaten und ruft den HTTP‑Endpunkt `POST /api/start_process` des Workers auf. Der Worker validiert die Eingaben serverseitig und startet den Camunda‑Prozess über die REST‑API:

```
POST /engine-rest/process-definition/key/SubscriptionOrderProcess/start
```

### User Task (Approval)

Der manueller Task (User Task) in Camunda wird vom Cloud-Team bearbeitet. Erst nach Genehmigung wird der External Task zur Subscription-Erstellung ausgeführt.

### Ergebnisvariablen

Nach erfolgreicher Erstellung werden folgende Ergebnisvariablen gesetzt:

- `subscriptionCreated` (Boolean): Gibt an, ob die Subscription erfolgreich erstellt wurde
- `subscriptionId` (String): Die eindeutige ID der neu erstellten Subscription
- `createdAt` (Timestamp): Der Zeitpunkt der Erstellung
- `responsibleEmail` (String): E-Mail der verantwortlichen Person für die Bestätigung

## Ordnerinhalt und Nutzung

Der Ordner `processes/` enthält alle Prozessartefakte für Camunda: die BPMN-Definitionen, die zugehörigen Formulare (.form) und diese README als technische Dokumentation. Er wird vom Worker genutzt, um Prozessinstanzen zu starten (`/api/start_process`), und vom Camunda-Modeler/Engine, um die BPMN-Definitionen zu deployen und auszuführen.

## Subscription_Order_Process_Final.bpmn

Finales Prozessmodell für die Subscription-Bestellung. Es bildet den genehmigungspflichtigen Ablauf ab und trennt manuelle Schritte (Approval) von automatisierten Aktivitäten (E-Mail-Benachrichtigung, Subscription-Erstellung) per External Task Pattern.

- **Prozess-ID / Key**: `SubscriptionOrderProcess` (Kollaborationstitel: “Azure Subscription Order Process”)
- **Lanes**: Customer (Start/Formular), Cloud Team (Genehmigung), Function/Automation (E-Mail + Provisionierung + Enden)
- **Ablauf**:
  1) Start: „Fill out order form“ (vom Frontend ausgelöst)
  2) External Task `send-order-received-email` sendet Eingangsbestätigung
  3) User Task „Approve Subscription Request“ (Cloud Team) mit read-only Bestelldaten und Entscheidung (`approved`, optional `rejectionReason`)
  4) Gateway „Approved?“ verzweigt: Ja → External Task `create-azure-subscription`; Nein → End „Request Rejected“
  5) Erfolgspfad endet in „Subscription Created“; setzt Ergebnisvariablen (ID, Timestamp, responsibleEmail)
- **External Tasks**: `send-order-received-email`, `create-azure-subscription` (vom Python-Worker gepollt)
- **Einsatz**: Wird deployt und von `POST /engine-rest/process-definition/key/SubscriptionOrderProcess/start` gestartet (via Worker-API `/api/start_process`).


## Integration mit Worker

Der Prozess arbeitet eng mit dem [External Task Worker](../app/README.md) zusammen. Die Kommunikation erfolgt über das Camunda REST API und das External Task Protocol.

> [⇧ **Back to main page**](../README.md)