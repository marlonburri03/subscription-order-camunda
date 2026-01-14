# Frontend – Azure Subscription Order Portal

Das Frontend stellt das Bestellformular für Azure Subscriptions dar, das direkt im Camunda-Container unter `/frontend/` ausgeliefert wird. Die Benutzer füllen das HTML-Formular aus, das Frontend validiert die Eingaben im Browser und startet dann über die Camunda REST-API den Subscription-Bestellprozess.

> **Hinweis:** Das Design und Layout des Frontends wurde mithilfe von Figma erstellt und anschließend in HTML/CSS umgesetzt.

## Was macht das Frontend?

Das Frontend zeigt ein Formular zur Erfassung von Verantwortlichen, Institut, Kostenstelle, gewünschten Umgebungen (dev/test/prod) und dem Subscription-Typ an. Nach dem Ausfüllen validiert es die Eingaben direkt im Browser und prüft dabei Pflichtfelder, das Email-Format und ob mindestens eine Umgebung ausgewählt wurde. Vor dem eigentlichen Prozessstart holt sich das Frontend ein Sicherheitstoken (CSRF-Token) von Camunda zur Absicherung der REST-API Kommunikation.

Anschliessend startet das Frontend für jede ausgewählte Umgebung eine separate Camunda-Prozessinstanz über die REST-API. Bei erfolgreicher Bestellung wird dem Benutzer ein grüner Banner mit der Bestätigung angezeigt. Wichtig zu verstehen ist, dass das Frontend nur den Prozess startet, die tatsächliche Erstellung der Azure Subscription erfolgt später durch den External Worker (Python Function), der die External Tasks aus dem Camunda-Prozess abarbeitet.

## Aufbau und Komponenten

### index.html

Die index.html enthält das komplette Bestellformular mit einem Header, der das Contoso Branding und den Titel zeigt. Der Hauptteil besteht aus mehreren Sektionen: Personal Details erfasst zwei Verantwortliche (jeweils Name, Shortname und Email), Billing Information fragt nach Institut, Projektname und Kostenstelle. Ein Dropdown ermöglicht die Auswahl des Subscription-Typs (z.B. "Production" oder "Development"), während Checkboxes die Auswahl der gewünschten Umgebungen (prod, dev, test) erlauben – wobei mindestens eine ausgewählt werden muss. Eine Terms Agreement Checkbox stellt sicher, dass die Bedingungen akzeptiert werden, bevor der Submit Button die Daten absendet.

Das Design verwendet Tailwind CSS direkt vom CDN und ist vollständig responsive. Custom-Styling wurde für Focus-States und ausgewählte Radio-Buttons bzw. Checkboxes implementiert, um eine intuitive Benutzererfahrung zu gewährleisten.

**Input-IDs (wichtig für script.js):**
- `firstResponsibleName`, `firstResponsibleShortname`, `firstResponsibleEmail`
- `secondResponsibleName`, `secondResponsibleShortname`, `secondResponsibleEmail`
- `institute`, `projectName`, `initialCostcenter`
- `subscriptionType` (dropdown)
- `environments` (checkboxes für prod, dev, test)
- `termsAgreed` (checkbox)

### config.js

Die config.js enthält die globale Konfiguration für das gesamte Frontend in Form eines JavaScript-Objekts `window.CONFIG`. Die `CAMUNDA_BASE_URL` ist standardmäßig eine leere Zeichenkette, was bedeutet, dass Frontend und Camunda auf dem gleichen Host laufen. Der `PROCESS_KEY` definiert den zu startenden BPMN-Prozess – hier muss zwingend `'SubscriptionOrderProcess_Final'` verwendet werden, da dies der aktuelle, deployed Prozess in Camunda ist. Frühere Versionen trugen noch den Namen `'SubscriptionOrderProcess'` ohne das "_Final" Suffix, diese sind jedoch veraltet.

```javascript
window.CONFIG = {
    CAMUNDA_BASE_URL: '',                         // Leere Zeichenkette = gleicher Host
    PROCESS_KEY: 'SubscriptionOrderProcess_Final', // Der Prozess-Key
    ENVIRONMENT: 'development',                    // 'development' oder 'production'
    SIMULATION_MODE: true,                         // true = kein echtes Azure (nur Prozess)
    VERSION: '1.0.0',
    BUILD_DATE: new Date().toISOString()
};
```

Das `ENVIRONMENT` Flag unterscheidet zwischen Entwicklung und Produktion, während `SIMULATION_MODE` steuert, ob der Worker später tatsächlich Azure Subscriptions erstellen soll (false) oder nur den Prozess durchläuft ohne Cloud-Resourcen anzulegen (true).

### script.js

Die script.js ist das Herzstück des Frontends mit insgesamt 498 Zeilen Code für Validierung und REST-Integration. Am Anfang der Datei befinden sich die Validierungsfunktionen: `validateField()` prüft einzelne Formularfelder, `validateEmail()` verwendet einen Regex-Check für das Email-Format, und `validateForm()` führt die Gesamtvalidierung aller Felder durch.

```javascript
function validateField(fieldId, errorMessage)     // Einzelfeld prüfen
function validateEmail(email)                     // Email-Regex
function validateForm()                           // Alle Felder prüfen
```

Die Validierung stellt sicher, dass alle Pflichtfelder ausgefüllt sind – dazu gehören beide Verantwortliche (jeweils Name, Shortname und Email), sowie Institut, Projektname und Kostenstelle. Email-Adressen werden mit dem Regex-Pattern `/.+@.+\..+/` geprüft. Außerdem muss mindestens eine Umgebung (prod/dev/test) ausgewählt sein und die Terms Agreement Checkbox angehakt werden, bevor das Formular abgesendet werden kann.

**CSRF-Token holen:** Bevor das Frontend den eigentlichen Prozess starten kann, muss es sich ein CSRF-Token von Camunda besorgen. Die Funktion `fetchCSRFToken()` führt zunächst einen GET-Request auf `/engine-rest/version` durch. Camunda sendet daraufhin entweder im Response-Header `X-CSRF-Token` oder als Cookie `XSRF-TOKEN` das benötigte Sicherheitstoken zurück, welches die Funktion ausliest und für den nachfolgenden POST-Request speichert.

```javascript
async function fetchCSRFToken() {
  1. GET /engine-rest/version (headers: { 'Accept': 'application/json' })
  2. Response Header 'X-CSRF-Token' oder Cookie 'XSRF-TOKEN' auslesen
  3. Token speichern für nächsten Request
}
```

**Process starten:** Mit dem erhaltenen CSRF-Token kann das Frontend nun die Camunda-Prozessinstanz starten. Der POST-Request geht an den Endpoint `/engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start` und enthält das Token sowohl als `X-CSRF-Token` als auch als `X-XSRF-TOKEN` im Header. Der Request-Body enthält die Process Variables (siehe unten), und durch `credentials: 'include'` werden auch die Cookies mitgesendet, die Camunda für die Session-Verwaltung benötigt.

```javascript
POST /engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start
Headers: {
  'X-CSRF-Token': <token>,
  'X-XSRF-TOKEN': <token>,
  'Content-Type': 'application/json'
}
Body: {
  variables: { ... }  // siehe unten
}
credentials: 'include'  // Cookies mitschicken
```

**Wichtig:** Pro ausgewählter Umgebung wird eine separate Prozessinstanz gestartet. Wählt der Benutzer beispielsweise "dev" und "prod", werden zwei unabhängige POST-Requests an Camunda gesendet, die zwei separate Prozessinstanzen erzeugen.

**Variables an Camunda (für jede Prozessinstanz):**
- `subscriptionName` — Auto-generiert: `sub-{institute}-{environment}-{projectName}` (z.B. `sub-contoso-prod-myapp`)
- `projectName` — Direkter Kopie aus Formular
- `responsible` — Nachname + Shortname (z.B. "Müller MM")
- `responsibleEmail` — Email erste Person
- `secondResponsible` — Nachname + Shortname zweite Person
- `secondResponsibleEmail` — Email zweite Person
- `orgunit` — Wird aus Institut generiert (z.B. "OU_contoso")
- `cost_center` — Direkter Kopie aus Formular
- `subscriptionType` — Wert aus Dropdown
- `environments` — Array aller ausgewählten Umgebungen (z.B. `['dev', 'test']`)
- `termsAgreed` — true/false
- `simulationMode` — Wert aus CONFIG
- **Intern abgeleitete Variablen:**
  - `workload` — Automatisch deriviert: "Production" falls "Production" in environments, sonst "DevTest"

**Fehlerbehandlung:**
```javascript
try {
  await submitForm();
} catch (error) {
  console.error('Fehler:', error);
  showError(error.message);  // Zeigt rotes Banner
}
```

## Wie kommt das Frontend nach Azure?

Das Frontend wird nicht separat deployed, sondern ist integraler Bestandteil des Camunda Docker Images. Während des `docker build` Prozesses werden die Frontend-Dateien aus dem lokalen `frontend/` Verzeichnis nach `/camunda/webapps/frontend` im Container-Image kopiert. Wenn der Container dann startet, liefert Tomcat (der in Camunda integrierte Webserver) das Frontend automatisch unter der URL `http://<camunda>:8080/frontend/` aus. Benutzer können dann einfach mit ihrem Browser auf `http://<camunda>:8080/frontend/index.html` zugreifen.

Dieser Ansatz hat den Vorteil, dass Frontend und Backend auf dem gleichen Host laufen und somit CORS-Probleme vermieden werden. Weitere Details zum Docker-Build-Prozess finden sich in der [docker/README.md](../docker/README.md).

## CSRF/CORS Handling

**CSRF (Cross-Site Request Forgery):** Camunda schützt seine REST API standardmäßig mit XSRF-Token gegen Cross-Site Request Forgery Angriffe. Das Frontend muss daher vor dem eigentlichen POST-Request zunächst ein Token via `GET /engine-rest/version` abholen. Dieses Token wird dann bei jedem weiteren Request sowohl als `X-CSRF-Token` als auch als `X-XSRF-TOKEN` im Header mitgeschickt. Zusätzlich verwendet das Frontend `credentials: 'include'` bei allen fetch()-Calls, damit Camunda die Session-Cookies erhält und die Anfrage korrekt zuordnen kann. Obwohl dieses CSRF-Handling komplex erscheint, ist es essentiell für die Sicherheit der API. Die exakte Implementierung kann in der `script.js` nachvollzogen werden.

**CORS (Cross-Origin Resource Sharing):** Da Frontend und Camunda normalerweise auf dem gleichen Host laufen (z.B. beide unter `http://localhost:8080`), sind CORS-Probleme nicht zu erwarten. Sollten Frontend und Backend dennoch auf verschiedenen Origins deployed werden, wird CORS über die Datei `docker/camunda-cors-fragment.xml` freigeschaltet, die entsprechende HTTP-Header konfiguriert.

## Konfiguration ändern

**Basis-URL** — In `config.js`:
```javascript
CAMUNDA_BASE_URL: ''  // Gleiches Origin (empfohlen)
```
oder
```javascript
CAMUNDA_BASE_URL: 'http://camunda.example.com:8080'  // Anderes Origin
```

**Simulation Mode** — In `config.js`:
```javascript
SIMULATION_MODE: false  // echte Azure Subscriptions erstellen
```

**Prozess-Key** — In `config.js`:
```javascript
PROCESS_KEY: 'SubscriptionOrderProcess_Final'
```
Falls du den Prozess in Camunda umbenennst, hier updaten.

## Lokale Entwicklung

**Frontend testen ohne Docker:**

1. Camunda Container starten:
```bash
cd docker && docker build -t camunda-custom . && docker run -p 8080:8080 camunda-custom
```

2. In neuem Terminal, einen Webserver im `frontend/` starten (wichtig wegen Cookies!):
```bash
cd frontend
python -m http.server 8081  # oder: npx http-server -p 8081
```

3. In `frontend/config.js` sicherstellen:
```javascript
CAMUNDA_BASE_URL: 'http://localhost:8080'  // auf Camunda zeigen
SIMULATION_MODE: true                       // keine echten Subscriptions
```

4. Browser öffnen: `http://localhost:8081`

5. Formular ausfüllen und absenden — sollte eine Erfolgsmeldung zeigen

**Debugging:**
- Browser Console (`F12`) — Logs zeigen Camunda-URL, CSRF-Token, Fehler
- Network Tab — Sehe den POST Request mit Headers und Response
- `config.js` editieren — SIMULATION_MODE togglen zum Testen ohne echte Azure-Calls

## Deployment (im Camunda Image)

Das Frontend ist Teil des Camunda Docker Images:

1. **Build Phase** — `docker/Dockerfile` kopiert Frontend-Dateien:
```dockerfile
COPY frontend /camunda/webapps/frontend
```

2. **Runtime** — Tomcat liefert es automatisch aus:
```
http://<camunda-host>:8080/frontend/
```

3. **Auf Azure** — Camunda läuft z.B. im ACI Container, Frontend ist verfügbar unter:
```
http://<app-gateway-oder-direct-ip>/frontend/
```

## REST-Endpunkte (was das Frontend aufruft)

| Methode | Endpoint | Zweck |
|---------|----------|-------|
| GET | `/engine-rest/version` | CSRF-Token holen |
| POST | `/engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start` | Prozess starten |

Beide Endpoints sind in Camunda bereits integriert.

## Bekannte Punkte

**Prozess-Key ist fix:** Der Prozess-Key `SubscriptionOrderProcess_Final` ist fest im Code verdrahtet und darf nicht einfach geändert werden, es sei denn, auch die BPMN-Prozessdefinition in Camunda wird entsprechend umbenannt. Diese Abhängigkeit muss bei Updates bedacht werden.

**Nur Browser-Validierung:** Die Validierung der Formulareingaben erfolgt ausschließlich im Browser durch JavaScript. Wenn ein Benutzer JavaScript deaktiviert hat, gibt es keinen Schutz vor ungültigen Eingaben. Zum Glück führt der Worker (Azure Functions) eine erneute serverseitige Validierung durch, bevor er die Azure Subscription erstellt – dies ist die eigentliche Sicherheitsschranke.

**Keine Authentifizierung:** Aktuell kann jeder, der Zugriff auf die URL `/frontend/` hat, Subscription-Anfragen stellen. Für eine produktive Umgebung sollte idealerweise ein Azure AD Login vorgeschaltet werden, um sicherzustellen, dass nur autorisierte Contoso-Mitarbeiter Subscriptions bestellen können.

**Simulation vs. Real:** Der `SIMULATION_MODE` in der Konfiguration entscheidet, ob der Worker echte Azure Subscriptions erstellt oder nur den Prozess durchläuft. Bei `true` werden keine Cloud-Ressourcen angelegt, bei `false` ruft der Worker die Azure Management API auf. Diese Einstellung muss vor dem Deployment korrekt gesetzt werden.

**Mehrere Prozessinstanzen:** Das Frontend startet für jede ausgewählte Umgebung eine separate Camunda-Prozessinstanz. Wählt ein Benutzer sowohl "dev" als auch "prod", entstehen zwei unabhängige Prozesse, die parallel ablaufen können.

## Performance & Sicherheit

**Performance:**
- Statisches HTML/CSS/JS — super schnell
- Tailwind CSS vom CDN — könnte gecacht werden
- Ein POST pro ausgewählter Umgebung (2-3 Requests normal)

**Sicherheit:**
- CSRF-Token handling: ✓ implementiert
- CORS: ✓ via web-fragment.xml
- Input-Sanitization: ⚠️ Nicht implementiert (XSS-Schutz fehlt)
- HTTPS: ⚠️ Nur in Produktion (über Application Gateway)
- CSP (Content Security Policy): ⚠️ Nicht konfiguriert

Für Produktion sollte überlegt werden:
- CSP Header (nur erlaubte JS-Quellen)
- Email-Validierung serverseitig (nicht nur Browser)
- Rate-Limiting (zu viele Requests pro Benutzer)
- HTTPS erzwingen

## Verbindung zu anderen Komponenten

- **Docker** — Frontend wird im Camunda Container ausgeliefert, siehe [docker/README.md](../docker/README.md)
- **Processes** — BPMN-Prozess `SubscriptionOrderProcess_Final`, siehe [processes/README.md](../processes/README.md)
- **Worker (app/)** — Läuft als Azure Function, empfängt Prozess-Events, siehe [app/README.md](../app/README.md)
- **Terraform (infra/)** — Deployt Camunda Container zu Azure, siehe [infra/README.md](../infra/README.md)

---

**Version:** 1.0.0  
**Zurück zu:** [README](../README.md)
