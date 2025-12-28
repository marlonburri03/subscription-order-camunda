# Camunda Docker Container

Der Camunda Docker Container bildet das Herzstück des Subscription-Bestellsystems. Hier liegt alles, was zum Camunda Docker Container gehört, Dockerfile, Startup-Script, und CORS-Konfiguration.  Der Container ist für die vollständige Orchestrierung der BPMN-Prozesse verantwortlich, stellt die REST-API für externe Komponenten bereit und hostet gleichzeitig das Frontend, über das Bestellungen erfasst werden.

Seine Hauptaufgabe ist es, Prozesse auszuführen und deren Zustand zu verwalten. Darüber hinaus stellt Camunda die notwendigen HTTP-Endpunkte bereit, um Prozesse zu starten, Tasks zu bearbeiten und External Tasks durch Worker abholen zu lassen. Zusätzlich wird das HTML/JavaScript-Frontend direkt im Container ausgeliefert, sodass das Bestellformular ohne zusätzliche Web-Infrastruktur erreichbar ist. Sowohl manuelle User Tasks (z. B. Genehmigungen) als auch technische External Tasks werden zentral durch die Engine verwaltet.

## Container-Setup

Das Dockerfile baut ein **Custom Image** auf Basis von `camunda/camunda-bpm-platform:tomcat-7.23.0`. Beim Build wird die BPMN-Datei in ein temporäres Verzeichnis gelegt, das Frontend unter `/camunda/webapps/frontend` abgelegt und eine CORS-Web-Fragment-Datei für die REST-API ergänzt, damit Browser-Aufrufe funktionieren. Zusätzlich kommt das Startup-Script ins Image und wird ausführbar gesetzt. Beim Start läuft Camunda als Hauptprozess, während das Script parallel im Hintergrund die BPMN-Definition per REST-API deployt.

### Startup-Script (camunda-startup.sh)

Das Bash-Script läuft nach dem Container-Start im Hintergrund und übernimmt zwei Dinge. Es wartet, bis die Camunda-REST-API bereit ist und deployed anschliessend alle BPMN-Dateien aus `/tmp` per REST-API mit `deploy-changed-only=true`, sodass nur neue oder geänderte Prozesse tatsächlich eingespielt werden. Falls ein Deployment fehlschlägt (z. B. Prozess existiert schon oder DB ist kurz nicht erreichbar), bleibt der Container trotzdem online. Die Logs zeigen an, was passiert ist. Über `CAMUNDA_BASE_URL` kann die Ziel-URL angepasst werden.

**ℹ️ Hinweis:** Das Startup-Script wurde mit Unterstützung von ChatGPT erstellt.

### CORS-Konfiguration (camunda-cors-fragment.xml)

Die XML-Datei ist ein Web Fragment für Tomcat und ergänzt die Standardkonfiguration, ohne die originale `web.xml` zu ersetzen. Sie sorgt dafür, dass Browser-Aufrufe vom ausgelieferten Frontend (`/frontend`) zur Camunda-REST-API (`/engine-rest`) nicht als Cross-Origin blockiert werden. Aktuell sind alle Origins und die typischen HTTP-Methoden (GET, POST, HEAD, OPTIONS, PUT, DELETE) zugelassen. Das ist für Entwicklung und Test bequem, sollte in Produktion aber auf erlaubte Domains eingeschränkt werden.

**ℹ️ Hinweis:** Die CORS-Konfiguration wurde mit Unterstützung von ChatGPT erstellt.

## Wie kommt der Container nach Azure?

Der Container wird in der GitLab CI/CD Pipeline in zwei Schritten gebaut und deployed. In der Build Stage wird das Docker Image aus den Dateien in `docker/`, `frontend/` und `processes/` gebaut und in die Azure Container Registry (ACR) gepusht. Danach deployt das Terraform-Modul `infra/modules/container` den Container in Azure. Es erstellt eine Azure Container Instance mit einer Managed Identity für sichere ACR-Authentifizierung, ordnet ihm eine Private IP im VNet zu und injiziert Environment Variables für die Datenbank-Connection. Der Container pullt sein Image anschliessend automatisch aus der ACR über die Managed Identity. Dadurch ist es nicht nötig ein Passwort im Code zu definieren.

## Der Lebenszyklus beim Start

Beim Container-Start läuft Camunda Tomcat als Hauptprozess parallel mit dem Startup-Script. Tomcat initialisiert sich, lädt die Camunda Engine und macht die REST API unter Port 8080 verfügbar, während das Script im Hintergrund auf die API wartet und dann alle BPMN-Dateien aus `/tmp` deployed. Das Script beendet sich danach, und der Container verarbeitet Prozesse. Camunda ist der kritische Prozess, wenn Camunda abstürzt, stirbt der Container. Das Startup-Script ist unkritisch. Fällt es aus, läuft der Container trotzdem weiter.

### Container-Lifecycle Diagramm

```mermaid
graph TD
    A["🚀 Container startet"] --> B["Prozess spaltet sich"]
    B --> C["Hauptprozess: Tomcat"]
    B --> D["Hintergrund: Startup-Script"]
    
    C --> C1["1️⃣ Tomcat initialisieren"]
    C1 --> C2["2️⃣ Camunda Engine laden"]
    C2 --> C3["3️⃣ REST API starten :8080"]
    C3 --> C4["4️⃣ Frontend ausgeliefern"]
    C4 --> C5["⏳ Wartet auf BPMN Deploy"]
    
    D --> D1["1️⃣ REST API Check Loop"]
    D1 -->|max 4,5 Min| D2["2️⃣ API antwortet? ✓"]
    D2 --> D3["3️⃣ BPMN-Dateien deployen"]
    D3 --> D4["4️⃣ Script beendet sich"]
    
    C5 -.->|BPMN erfolgreich| E
    D4 -.->|Script Done| E
    
    E["✅ Container produktiv"] --> F["• Prozesse verarbeiten"]
    E --> G["• REST API verfügbar"]
    E --> H["• Frontend erreichbar"]
    
    style A fill:#e1f5ff
    style E fill:#c8e6c9
    style C fill:#fff9c4
    style D fill:#fff9c4
```

## Environment Variables

Der Container benötigt folgende Environment Variables für den Betrieb. Sie werden vom Terraform-Modul `infra/modules/container` automatisch injiziert:

| Variable | Beschreibung | Quelle |
|----------|-------------|--------|
| `DB_DRIVER` | JDBC Driver für PostgreSQL | Hardcodiert: `org.postgresql.Driver` |
| `DB_URL` | Verbindungs-URL zur PostgreSQL-Datenbank | Terraform Output |
| `DB_USER` | Datenbank-Benutzer | Terraform Output |
| `DB_PASSWORD` | Datenbank-Passwort (sensitiv) | GitLab Variable: `POSTGRES_ADMIN_PASSWORD` |
| `JAVA_OPTS` | JVM-Parameter für Tomcat | Hardcodiert: `-Xmx512m -Xms256m` |

**Startup-Script spezifisch:**
| Variable | Beschreibung | Default |
|----------|-------------|---------|
| `CAMUNDA_BASE_URL` | URL der Camunda REST API | `http://localhost:8080` |
| `CAMUNDA_READY_ATTEMPTS` | Max. Readiness-Check-Versuche | `90` |
| `CAMUNDA_READY_SLEEP` | Wartezeit zwischen Versuchen (Sekunden) | `3` |

**GitLab CI/CD Variables:**
Die folgenden Variablen müssen in GitLab als **masked + protected** konfiguriert sein:
- `POSTGRES_ADMIN_PASSWORD` — Passwort für PostgreSQL Admin-User
- `ARM_CLIENT_ID`, `ARM_CLIENT_SECRET`, `ARM_TENANT_ID` — Service Principal (siehe [bootstrap/README.md](../bootstrap/README.md))

## Wichtige Hinweise

**BPMN Updates:** Änderungen an der `.bpmn` Datei in `processes/` werden nach dem Push zum GitLab automatisch von der Pipeline neu gebaut und deployed. Camunda erkennt neue Prozessversionen automatisch, laufende Instanzen nutzen weiterhin die alte Version, neue Instanzen die neue.

**Frontend Updates:** Änderungen in `frontend/` (HTML, JavaScript, CSS) erfordern ein neues Image-Build und Container-Restart. Das Frontend ist komplett ins Image eingebaut, kein separates Deployment nötig.

**CORS für Produktion:** Aktuell ist `cors.allowed.origins = *` gesetzt (alle Origins). Für Produktion sollte dies in `docker/camunda-cors-fragment.xml` auf explizite Domains eingeschränkt werden.

> [⇧ **Back to main page**](../README.md)