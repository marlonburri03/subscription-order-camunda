# 5.2 Camunda Docker Container

> 📍 **Navigation**: [← Hauptdokumentation](../README.md) · [Umsetzung](../README.md#5-umsetzung) · [5.3.3 Camunda Container](../README.md#533-camunda-container)

Der Camunda Docker Container bildet das zentrale Element des Subscription-Bestellsystems. In ihm läuft die Camunda Platform 7.23.0 auf Basis von Tomcat. Der Container ist für die vollständige Orchestrierung der BPMN-Prozesse verantwortlich, stellt die REST-API für externe Komponenten bereit und hostet gleichzeitig das Frontend, über das Bestellungen erfasst werden.

Seine Hauptaufgabe ist es, Prozesse auszuführen und deren Zustand zu verwalten. Darüber hinaus stellt Camunda die notwendigen HTTP-Endpunkte bereit, um Prozesse zu starten, Tasks zu bearbeiten und External Tasks durch Worker abholen zu lassen. Zusätzlich wird das HTML/JavaScript-Frontend direkt im Container ausgeliefert, sodass das Bestellformular ohne zusätzliche Web-Infrastruktur erreichbar ist. Sowohl manuelle User Tasks (z. B. Genehmigungen) als auch technische External Tasks werden zentral durch die Engine verwaltet.

## Container-Setup

Im Ordner `docker/` befinden sich alle Dateien, die für den Build und die Initialisierung des Camunda-Containers notwendig sind.

### Dockerfile

Das Dockerfile erweitert das offizielle Camunda-Base-Image (`camunda/camunda-bpm-platform:tomcat-7.23.0`) zu einem projektspezifischen Custom Image. Beim Build werden die BPMN-Prozessdefinitionen in ein temporäres, beschreibbares Verzeichnis kopiert, damit sie später automatisiert deployed werden können. 

Zusätzlich wird das Frontend unter `/camunda/webapps/frontend` bereitgestellt, sodass es direkt über den Camunda-Tomcat ausgeliefert wird. Um Browser-Zugriffe vom Frontend auf die Camunda-REST-API zu ermöglichen, wird eine CORS-Konfiguration eingebunden. Ein Startup-Script wird integriert und ausführbar gemacht, Berechtigungen werden korrekt gesetzt, und beim Container-Start wird Camunda als Hauptprozess gestartet, während das Deployment-Script parallel ausgeführt wird.

### Startup-Script (camunda-startup.sh)

Das Script `camunda-startup.sh` sorgt dafür, dass beim Start des Containers automatisch die aktuellen BPMN-Prozesse deployed werden. Es wartet zunächst darauf, dass die Camunda-REST-API erreichbar ist, und prüft dies über einen einfachen Readiness-Check. 

Sobald die Engine verfügbar ist, werden alle BPMN-Dateien aus dem temporären Verzeichnis über die REST-API deployed. Dabei wird bewusst die Option verwendet, nur geänderte Prozesse neu zu deployen. Selbst wenn das Deployment fehlschlägt, läuft der Container stabil weiter. Umfangreiche Log-Ausgaben machen den Ablauf transparent und nachvollziehbar.

### CORS-Konfiguration (camunda-cors-fragment.xml)

Die Datei `camunda-cors-fragment.xml` ergänzt die Tomcat-Konfiguration um einen CORS-Filter. Dadurch sind Browser-Requests vom Frontend zur Camunda-REST-API erlaubt. 

In der aktuellen Konfiguration werden alle Origins zugelassen, was für Entwicklungs- und Testumgebungen praktisch ist. **Für einen produktiven Betrieb sollte dies jedoch auf explizite Domains eingeschränkt werden.** Ohne diese Konfiguration würden moderne Browser die REST-Aufrufe blockieren.

## Terraform Container-Modul

Die Azure-seitige Bereitstellung des Camunda-Containers erfolgt über das Terraform-Modul `infra/modules/container`. Dieses Modul erstellt die gesamte Infrastruktur, die für den Betrieb notwendig ist.

Es definiert eine Azure Container Registry, in der die Custom Camunda Images abgelegt werden. Diese Registry dient als zentrale Quelle für die CI/CD-Pipeline und ermöglicht einen kontrollierten Image-Pull durch die Laufzeitumgebung. Zusätzlich wird eine Azure Container Instance erstellt, in der der Camunda-Container ausgeführt wird. CPU-, Speicher-, Port-Konfiguration und Netzwerkanbindung sind klar definiert.

Besonders wichtig ist die Verwendung einer User-Assigned Managed Identity, über die der Container sicher mit anderen Azure-Ressourcen interagieren kann, ohne Zugangsdaten im Image zu hinterlegen. Die Verbindung zur externen PostgreSQL-Datenbank wird über Umgebungsvariablen hergestellt, die beim Start des Containers injiziert werden.

## Architektur

Durch die klare Trennung zwischen Container-Image, Startup-Logik und Infrastruktur-Definition bleibt das System gut wartbar und erweiterbar. Änderungen am Prozess oder Frontend erfordern lediglich ein neues Image, während die Infrastruktur stabil über Terraform verwaltet wird.

## Dateistruktur

```
docker/
├── Dockerfile                    # Custom Camunda Image
├── camunda-startup.sh           # Automatisiertes Prozess-Deployment
├── camunda-cors-fragment.xml    # CORS-Konfiguration für Tomcat
└── README.md                    # Diese Datei
```
