# Frontend – Azure Subscription Order Portal

Dieses Frontend stellt ein Bestellformular für Azure Subscriptions bereit und wird im Camunda‑Container unter `/frontend/` (Tomcat Webapps) ausgeliefert. Es startet Camunda‑Prozesse direkt über die Camunda REST‑API und zeigt dem Benutzer verständliche Validierungs- und Erfolgsmeldungen.

## Überblick
- Zweck: Erfassung der Bestelldaten und Start des BPMN‑Prozesses `SubscriptionOrderProcess_Final`
- Auslieferung: Bestandteil des Camunda Docker‑Images (siehe `docker/Dockerfile`)
- Architektur: Statisches HTML/CSS/JS (Tailwind via CDN), direkte Calls an Camunda REST
- Sicherheit: CSRF‑Handling, CORS‑Konfiguration über `web-fragment.xml`

## Verzeichnisstruktur
```
frontend/
├─ index.html   # UI, Formular und Layout
├─ config.js    # Umgebungskonfiguration (Base‑URL, Flags)
└─ script.js    # Form‑Validierung und REST‑Integration
```

## Funktionsweise

**Zwei mögliche Prozessstart-Szenarien:**

**Szenario 1: Direct Camunda REST (aktuell aktiv)**
- Frontend sendet direkt an Camunda REST API
- `POST /engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start`
- Vorteil: Einfach, keine weitere API nötig
- Nachteil: Validierung nur im Browser möglich

**Szenario 2: Via Worker-Gateway (optional)**
- Frontend sendet an Worker API
- `POST /api/start_process` (Worker Gateway)
- Worker validiert serverseitig via `SubscriptionInputValidator`
- Worker startet dann erst Camunda-Prozess
- Vorteil: Serverseitige Validierung, Idempotenz, Caching
- Nachteil: Ein zusätzlicher Hop

**Formularvalidierung (Browser):**
- Pflichtfelder gefüllt? (Name, Email, Institut, Kostenstelle, etc.)
- Für jede ausgewählte Umgebung (z. B. dev/test/prod) wird eine eigene Prozessinstanz gestartet
- Start des Prozesses via `POST /engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start`
- Anzeige eines Erfolgsbanners inkl. Prozess-ID

## REST‑Integration und CSRF/CORS
- Basis‑URL: `CONFIG.CAMUNDA_BASE_URL` (leer = gleicher Host wie Camunda)
- CSRF‑Handling: 
  1) Vorab `GET /engine-rest/version` (setzt Cookie `XSRF-TOKEN`)
  2) Token aus Response‑Header oder Cookie lesen
  3) Token als `X-CSRF-TOKEN` und `X-XSRF-TOKEN` mitsenden
- `fetch(..., credentials: 'include')` aktiviert, damit Cookies übertragen werden
- CORS wird im Camunda REST via `docker/camunda-cors-fragment.xml` freigeschaltet

## Konfiguration (`config.js`)
Wichtige Felder:
- `CAMUNDA_BASE_URL`: z. B. `''` (gleiches Origin) oder `"http://localhost:8080"`
- `PROCESS_KEY`: Standard `SubscriptionOrderProcess_Final`
- `ENVIRONMENT`: `development` | `production`
- `SIMULATION_MODE`: `true` vermeidet echte Cloud‑Erstellung (nur Prozesslauf)

Beispiel:
```javascript
window.CONFIG = {
  CAMUNDA_BASE_URL: 'http://localhost:8080',
  PROCESS_KEY: 'SubscriptionOrderProcess_Final',
  ENVIRONMENT: 'development',
  SIMULATION_MODE: true,
  VERSION: '1.0.0',
  BUILD_DATE: new Date().toISOString()
};
```

## Lokale Entwicklung
1) Camunda (Docker‑Container) starten und sicherstellen, dass `engine-rest` erreichbar ist
2) Statischen Webserver im `frontend/` starten (wegen Cookies/CSRF, nicht per `file://` öffnen)

Beispiele:
```bash
# Node http-server (installiert via npx)
npx http-server frontend -p 8081 --cors

# Alternativ: VS Code "Live Server" Extension verwenden
```
3) In `frontend/config.js` die `CAMUNDA_BASE_URL` auf `http://localhost:8080` setzen
4) Browser öffnen: `http://localhost:8081/` und Formular testen

## Deployment (im Camunda Image)
- Siehe `docker/Dockerfile`: Dateien werden nach `/camunda/webapps/frontend` kopiert
- Aufruf im Betrieb: `http://<camunda-host>:8080/frontend/`

## API‑Endpunkte
- `GET /engine-rest/version` (CSRF/Reachability‑Check)
- `POST /engine-rest/process-definition/key/{PROCESS_KEY}/start` (Prozessstart)

## Hinweise & Grenzen
- Derzeit startet das Frontend den Prozess direkt über die Camunda REST‑API. Die eigentliche Subscriptions‑Erstellung erfolgt später im Worker (External Task).
- Falls stattdessen ein „Worker‑Gateway“ genutzt werden soll (z. B. `POST /api/start_process`), kann `script.js` entsprechend angepasst werden (Input‑Validierung könnte dann serverseitig erfolgen).
- Für produktive Umgebungen eignen sich zusätzliche Header/Proxies (z. B. über ein Application Gateway) und härtere CSP‑Konfigurationen.

> [⇧ **Back to main page**](../README.md)