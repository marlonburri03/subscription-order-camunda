# Frontend – Azure Subscription Order Portal

Das Frontend ist eine statische Single-Page-Webanwendung, die das Bestellformular für Azure Subscriptions bereitstellt. Es basiert auf reinem **HTML, CSS und Vanilla JavaScript**. Für das Styling nutzt es Tailwind CSS und für die Kommunikation mit Camunda die Browser Fetch API.

Das Frontend wird direkt im Camunda-Container unter `/camunda/webapps/frontend/` ausgeliefert. Die Benutzer füllen das HTML-Formular aus und das Frontend validiert die Eingaben lokal im Browser und startet dann über die REST-API einen Camunda-Prozess für die Bestellung.

> **Hinweis:** Das Design und Layout des Frontends wurde mithilfe von Figma erstellt und anschliessend in HTML/CSS umgesetzt.

## Benutzer-Workflow und Prozessablauf

Das Frontend zeigt ein Formular zur Erfassung von Verantwortlichen, Institut, Kostenstelle, gewünschten Umgebungen (dev/test/prod) und dem Subscription-Typ an. Nach dem Ausfüllen validiert es die Eingaben direkt im Browser und prüft dabei Pflichtfelder, das Email-Format und ob mindestens eine Umgebung ausgewählt wurde. Vor dem eigentlichen Prozessstart holt sich das Frontend ein Sicherheitstoken (CSRF-Token) von Camunda zur Absicherung der REST-API Kommunikation.

Anschliessend startet das Frontend für jede ausgewählte Umgebung eine separate Camunda-Prozessinstanz über die REST-API. Bei erfolgreicher Bestellung wird dem Benutzer ein grüner Banner mit der Bestätigung angezeigt. Wichtig zu verstehen ist, dass das Frontend nur den Prozess startet, die tatsächliche Erstellung der Azure Subscription erfolgt später durch den External Worker (Python Function), der die External Tasks aus dem Camunda-Prozess abarbeitet.

## Aufbau und Komponenten

### index.html

Die index.html enthält das komplette Bestellformular mit einem Header, der das Contoso Branding und den Titel zeigt. Der Hauptteil besteht aus mehreren Sektionen: Personal Details erfasst zwei Verantwortliche (jeweils Name, Shortname und Email), Billing Information fragt nach Institut, Projektname und Kostenstelle. Ein Dropdown ermöglicht die Auswahl des Subscription-Typs (z.B. "Production" oder "Development"), während Checkboxes die Auswahl der gewünschten Umgebungen (prod, dev, test) erlauben, wobei mindestens eine ausgewählt werden muss. Eine Terms Agreement Checkbox stellt sicher, dass die Bedingungen akzeptiert werden, bevor der Submit Button die Daten absendet.

Das Design verwendet Tailwind CSS und ist vollständig responsive und funktioniert somit auf allen Bildschirmgrössen. Das Custom-Styling wurde für Focus-States und ausgewählte Radio-Buttons bzw. Checkboxes implementiert, um eine intuitive Benutzererfahrung zu gewährleisten.

**Input-IDs (wichtig für script.js):**
- `firstResponsibleName`, `firstResponsibleShortname`, `firstResponsibleEmail`
- `secondResponsibleName`, `secondResponsibleShortname`, `secondResponsibleEmail`
- `institute`, `projectName`, `initialCostcenter`
- `subscriptionType` (dropdown)
- `environments` (checkboxes für prod, dev, test)
- `termsAgreed` (checkbox)

### config.js

Die config.js enthält die globale Konfiguration für das gesamte Frontend in Form eines JavaScript-Objekts `window.CONFIG`. Die `CAMUNDA_BASE_URL` ist standardmässig eine leere Zeichenkette, was bedeutet, dass Frontend und Camunda auf dem gleichen Host laufen. Der `PROCESS_KEY` definiert den zu startenden BPMN-Prozess, hier muss zwingend `'SubscriptionOrderProcess_Final'` verwendet werden, da dies der aktuelle, deployed Prozess in Camunda ist.

```javascript
window.CONFIG = {
    CAMUNDA_BASE_URL: '',                         // Leere Zeichenkette = gleicher Host
    PROCESS_KEY: 'SubscriptionOrderProcess_Final', // Der Prozess-Key
    ENVIRONMENT: 'development',                    // 'development' oder 'production'
    SIMULATION_MODE: true,                         // true = kein effektive erstellung (nur Test)
    VERSION: '1.0.0',
    BUILD_DATE: new Date().toISOString()
};
```

Das `ENVIRONMENT` Flag unterscheidet zwischen Entwicklung und Produktion, während `SIMULATION_MODE` steuert, ob der Worker später tatsächlich Azure Subscriptions erstellen soll (false) oder nur den Prozess durchläuft ohne Cloud-Resourcen anzulegen (true).

### script.js

Die script.js ist das Herzstück des Frontends und ist für die Validierung und REST-Integration zuständig. Am Anfang der Datei befinden sich die Validierungsfunktionen: `validateField()` diese prüfen einzelne Formularfelder, `validateEmail()` verwendet einen Regex-Check für das Email-Format, und `validateForm()` führt die Gesamtvalidierung aller Felder durch.

```javascript
function validateField(fieldId, errorMessage)     // Einzelfeld prüfen
function validateEmail(email)                     // Email-Regex
function validateForm()                           // Alle Felder prüfen
```

Die Validierung stellt sicher, dass alle Pflichtfelder ausgefüllt sind. Dazu gehören beide Verantwortliche (jeweils Name, Shortname und Email), sowie Institut, Projektname und Kostenstelle. Email-Adressen werden mit dem Regex-Pattern `/.+@.+\..+/` geprüft. Ausserdem muss mindestens eine Umgebung (prod/dev/test) ausgewählt sein und die Terms Agreement Checkbox angehakt werden, bevor das Formular abgesendet werden kann.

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
- `subscriptionName` -> Auto-generiert: `sub-{institute}-{environment}-{projectName}` (z.B. `sub-contoso-prod-myapp`)
- `projectName` -> Direkter Kopie aus Formular
- `responsible` -> Nachname + Shortname (z.B. "Müller MM")
- `responsibleEmail` -> Email erste Person
- `secondResponsible` -> Nachname + Shortname zweite Person
- `secondResponsibleEmail` -> Email zweite Person
- `orgunit` -> Wird aus Institut generiert (z.B. "OU_contoso")
- `cost_center` -> Direkter Kopie aus Formular
- `subscriptionType` -> Wert aus Dropdown
- `environments` -> Array aller ausgewählten Umgebungen (z.B. `['dev', 'test']`)
- `termsAgreed` -> true/false
- `simulationMode` -> Wert aus CONFIG

## Frontend-Integration im Docker Image

Das Frontend wird nicht separat deployed, sondern ist integraler Bestandteil des Camunda Docker Images. Während des `docker build` Prozesses werden die Frontend-Dateien aus dem lokalen `frontend/` Verzeichnis nach `/camunda/webapps/frontend` im Container-Image kopiert. Wenn der Container dann startet, liefert Tomcat (der in Camunda integrierte Webserver) das Frontend automatisch unter der URL `http://<camunda>:8080/frontend/` aus. Benutzer können dann einfach mit ihrem Browser auf `http://<camunda>:8080/frontend/index.html` zugreifen. Weitere Details zum Docker-Build-Prozess befinden sich in der [docker/README.md](../docker/README.md) Dokumentation.

## CSRF/CORS Handling

**CSRF (Cross-Site Request Forgery):** Camunda schützt seine REST API standardmässig mit XSRF-Token gegen Cross-Site Request Forgery Angriffe. Das Frontend muss daher vor dem eigentlichen POST-Request zunächst ein Token via `GET /engine-rest/version` abholen. Dieses Token wird dann bei jedem weiteren Request sowohl als `X-CSRF-Token` als auch als `X-XSRF-TOKEN` im Header mitgeschickt. Zusätzlich verwendet das Frontend `credentials: 'include'` bei allen fetch()-Calls, damit Camunda die Session-Cookies erhält und die Anfrage korrekt zuordnen kann. Obwohl dieses CSRF-Handling komplex erscheint, ist es essentiell für die Sicherheit der API. Die exakte Implementierung kann in der `script.js` nachvollzogen werden.

**CORS (Cross-Origin Resource Sharing):** Das CORS-File `docker/camunda-cors-fragment.xml` ist **essentiell**, auch wenn Frontend und Camunda auf dem gleichen Host laufen. Der Grund: Tomcat behandelt verschiedene Webapp-Contexts als separate Security-Bereiche. Das Frontend läuft unter `/camunda/webapps/frontend`, die REST-API unter `/camunda/webapps/engine-rest`. Browser erzwingen daher CORS-Checks für Requests zwischen diesen Contexts. Ohne das CORS-File würde der Browser die API-Requests blockieren. Details zur CORS-Konfiguration finden sich in der [docker/README.md](../docker/README.md) Dokumentation.

## REST-Endpunkte (was das Frontend aufruft)

| Methode | Endpoint | Zweck |
|---------|----------|-------|
| GET | `/engine-rest/version` | CSRF-Token holen |
| POST | `/engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start` | Prozess starten |

Beide Endpoints sind in Camunda bereits integriert.

> [⇧ **Back to main page**](../README.md)