# Azure Subscription Provisioning with Camunda

![Titelbild](./img/Titelbild.png)
*Das Image wurde mit Microsoft Copilot erstellt.*

# Inhaltsverzeichnis

[[ _TOC_ ]]

&nbsp;

---

## 1 Einleitung

In dieser Arbeit wird ein Bestellprozess für Azure Subscriptions[^1] entwickelt, der die automatisierte Bereitstellung von Subscriptions in Microsoft Azure mithilfe des BPMN-Tools Camunda abbildet. Es handelt sich dabei um den ersten von mir modellierten BPMN Prozess dieser Art. Die Lösung dient als proof of concept (POC) für die Contoso University und sofern sich das Konzept bewährt, ist eine Weiterentwicklung und produktive Einführung vorgesehen.

Die Arbeit stützt sich auf das im zweiten Semester des Lehrgangs zum dipl. Informatiker HF mit Vertiefung in Cloud Native erarbeitete Fachwissen und wurde von Marlon Burri als Einzelarbeit konzipiert und umgesetzt.

## 1.1 Behandelte Module

- Geschäftsprozesse (BPMN)
- Microsoft Azure Cloud
- Projektmanagement
- Function as a Service (Python)

---

# 2 Projektorganisation

```mermaid

flowchart LR
  subgraph Projekthierarchie
    direction TB
    subgraph Studierender

        Stud[Marlon Burri]
    end
    subgraph Dozenten
        direction LR
        Fachdozent[Fachdozent] --- Projektleiter[Projektleiter]
        Projektleiter --- Lehrgangsleiter[Lehrgangsleiter]
    end
  end
  Studierender --- Dozenten

```

## 2.1 Problemstellung

Im heutigen Cloud-Umfeld werden Azure Subscriptions häufig manuell über das Azure Portal erstellt. Dieser Prozess ist zeitaufwändig, fehleranfällig und oft nicht ausreichend dokumentiert. Zudem fehlt häufig eine einheitliche Governance, wer wann welche Subscriptions beantragt und zu welchem Zweck sie erstellt wurde. Mit dieser Arbeit soll ein automatisierter Bestellprozess für Azure Subscriptions entwickelt werden. Der Prozess wird mit Camunda als BPM-System modelliert und automatisiert die Erstellung der Subscriptions direkt in Microsoft Azure. Ziel ist es, den Ablauf zu standardisieren, nachvollziehbar zu gestalten und Governance-Vorgaben automatisiert umzusetzen. 

## 2.2 Aufgabenstellung

Basierend auf der beschriebenen Problemstellung ist das Ziel dieser Arbeit die Entwicklung eines automatisierten Bestellprozesses für Azure Subscriptions. Der Prozess soll die manuelle Erstellung im Azure Portal ablösen und eine standardisierte, nachvollziehbare und governance-konforme Bereitstellung von Subscriptions ermöglichen.

Zur Umsetzung wird das BPMN-Tool Camunda eingesetzt, um den gesamten Bestell- und Genehmigungsprozess zu modellieren und zu automatisieren. Nach erfolgreicher Genehmigung soll der Prozess die Erstellung der Azure Subscriptions direkt über eine Schnittstelle zu Microsoft Azure anstossen.

## 2.3 Ziele

- Modellierung eines End-to-End-Bestellprozesses in Camunda (BPMN), der die Beantragung, Genehmigung und Erstellung von Azure Subscriptions abbildet
- Technische Integration von Camunda mit Azure unter Verwendung der Azure‑REST‑API, der Azure CLI oder alternativ OpenTofu (Terraform). 
- Aufbau einer SCRUM[^20]-basierten Projektstruktur mit Jira[^25] für Planung und Sprint[^21]-Tracking sowie GitLab für Code, Dokumentation und CI/CD. 
- Erstellung einer vollständigen Projektdokumentation mit Prozessbeschreibung, Architekturübersicht und Lessons Learned. 

## 2.4 Sachmittel

- Microsoft Azure Portal & CLI 
- Camunda Platform 
- GitLab 
- Jira (SCRUM-Board) 
- Visual Studio Code 
- Miro Board
- AI-Tools (Chatgpt, Gemini, Copilot etc.) 
- Terraform (OpenTofu)
- Python

## 2.5 Vorgaben, Methoden und Werkzeuge

__Projektmethodik:__  

Für die Umsetzung des Projekts wird SCRUM als agile Projektmanagementmethode verwendet. Die Entwicklung erfolgt iterativ, wodurch regelmässig funktionsfähige Zwischenergebnisse entstehen, die überprüft und bei Bedarf angepasst werden können. Nach jedem Sprint werden Reviews und Retrospektiven durchgeführt, um das weitere Vorgehen gezielt zu optimieren und Erfahrungen aus den vorangegangenen Phasen einzubeziehen.

__Projektmanagement:__  

Für die Planung und Steuerung des Projekts wird Jira eingesetzt. Dort werden alle User Stories[^22], Tasks und Sprints gepflegt, um eine klare Struktur und transparente Fortschrittskontrolle zu gewährleisten.

__Versionsverwaltung und Dokumentation:__  

GitLab wird zur Versionsverwaltung, Dokumentation und Nachverfolgung sämtlicher Änderungen verwendet. Alle Projektdateien, Prozessdefinitionen und Skripte werden zentral in einem GitLab-Repository verwaltet. Die Dokumentation des Projekts erfolgt fortlaufend in Markdown-Dateien innerhalb des Repositories und wird mit Commit Messages ergänzt, um die Nachvollziehbarkeit aller Änderungen sicherzustellen. 

__Technische Umsetzung:__  

Camunda wird im Projekt als zentrale Workflow-Engine eingesetzt und über Service Tasks mit Azure verbunden. Die Authentifizierung gegenüber Azure kann auf verschiedene Weise erfolgen. Mittels eines Service Principals, dessen Zugangsdaten (Client ID, Secret, Tenant ID) als Environment Variables sicher hinterlegt werden. Oder mittels der Integration mit dem Azure Key Vault, um Secrets zentral und sicher zu verwalten. Wenn Camunda in Azure läuft, kann optional eine Managed Identity verwendet werden, wodurch keine Secrets mehr manuell gespeichert werden müssen. Damit wird sichergestellt, dass der Camunda-Prozess sicher auf die Azure-API zugreifen kann, um Subscriptions automatisch zu erstellen, ohne sensible Daten im Code oder im Modell abzulegen. Welche Methode letztendlich verwendet wird, werde ich im Verlauf des Projektes noch herausfinden müssen. 

__Prozessmodellierung und Automatisierung:__    

Im Projekt wird der Geschäftsprozess mit Camunda Modeler unter Verwendung des BPMN 2.0 Standards modelliert. Der modellierte Prozess beinhaltet die Beantragung, Genehmigung und automatische Erstellung von Azure Subscriptions. Für die technische Umsetzung der Cloud-Automatisierung werden je nach Szenario die Azure‑REST‑API, die Azure CLI oder OpenTofu (Terraform‑kompatibel) eingesetzt. Als Code Editor wird Visual Studio Code verwendet. 

__Test und Validierung:__  
  
Das Testing erfolgt während jedem Sprint. Nach der Implementierung einzelner Prozessschritte werden Funktions- und Integrationstests durchgeführt. Am Ende des Projekts werden zusätzlich Testfälle definiert, um den vollständigen End-to-End-Prozess zu prüfen und die korrekte Erstellung der Azure Subscriptions zu validieren.

__Arbeitsumgebung:__

Die Umsetzung des Projekts erfolgt vollständig lokal auf meinem Laptop. Dort entwickle ich den gesamten Code und pushte ihn anschliessend in mein GitLab-Repository. Das Terraform-Statefile wird nicht lokal gespeichert, sondern liegt zentral in einem Azure Blob Storage Container. Dadurch spiegelt es jederzeit den aktuellen Stand der bereitgestellten Infrastruktur wider und ermöglicht eine saubere, versionskontrollierte Arbeitsweise. Als Code-Editor nutze ich Visual Studio Code, da er mir eine effiziente Entwicklungsumgebung mit nützlichen Erweiterungen für Terraform, Git und Azure bietet. Sämtliche Azure-Ressourcen werden im Azure Dev Tenant der Contoso University erstellt.

__Nicht Teil des Projektes:__  

Die vollständige produktive Umsetzung und Integration des entwickelten Prozesses in den laufenden Betrieb ist nicht Teil dieser Arbeit. Die Implementierung und der produktive Einsatz erfolgen ausserhalb des Rahmens der Semesterarbeit und werden gegebenenfalls zu einem späteren Zeitpunkt realisiert. Ziel dieser Arbeit ist es, einen funktionsfähigen Prototypen bzw. Proof of Concept zu erstellen, der als Grundlage für eine spätere produktive Einführung dienen kann.

__Risikoanalyse:__

Im Rahmen dieses Projekts wurde eine Risikoanalyse durchgeführt und in der folgenden Matrix visualisiert. Dabei wurden potenzielle Risiken identifiziert und dokumentiert. Zu jedem Risiko wurde eine passende Massnahme definiert, die entweder im Falle des Eintritts des Risikos ergriffen oder präventiv im Vorhinein umgesetzt wird.

Das Risikolevel wird durch die Bewertung der Eintrittswahrscheinlichkeit und der Auswirkung eines Risikos auf einer Skala von 1 bis 5 definiert und anschliessend zusammengerechnet. Die Eintrittswahrscheinlichkeit gibt an, wie wahrscheinlich es ist, dass ein bestimmtes Risiko tatsächlich eintritt. Sie wird auf einer Skala von 1 (niedrig) bis 5 (sehr hoch) bewertet. Die Auswirkung beschreibt, wie gravierend die Folgen sind, wenn das Risiko tatsächlich eintritt. Sie wird ebenfalls auf einer Skala von 1 (niedrig) bis 5 (sehr hoch) bewertet. *(Dieser Text wurde mithilfe von ChatGPT geschrieben, 2025).*

Das Risiko-Level wird in folgende Gruppen eingestuft:
* 🔴 __Sehr hoch__ (15–25)
* 🟠 __Hoch__ (10–14)
* 🟡 __Mittel__ (5–9)
* 🟢 __Niedrig__ (1–4)

![RisikoMatrix](img/RisikoAnalyse.png)
&nbsp;
*Screenshot von meiner Risiko Matrix aus data/RisikoMatrix.xlsx.*

&nbsp;
&nbsp;  

| Risiko-ID | Beschreibung                                                                                  | Wahrscheinlichkeit | Auswirkung   | Risiko-Level | Farbe            | Massnahmen                                                                                 |
|-----------|-----------------------------------------------------------------------------------------------|--------------------|--------------|--------------|------------------|--------------------------------------------------------------------------------------------|
| R1        | Fehlerhafte Modellierung oder Automatisierung im Camunda-Prozess führt zu falscher Ausführung | 1 (niedrig)         | 4 (hoch)     | 4           | 🟢 Niedrig         | Sorgfältige Modellierung, Peer-Review, Tests und Simulationen vor Produktivsetzung         |
| R2        | Fehlende oder fehlerhafte Authentifizierung gegenüber Azure                                   | 2 (niedrig)        | 5 (sehr hoch)| 10           | 🟠 Hoch          | Einsatz von Service Principals, Secrets sicher speichern, Authentifizierung testen         |
| R3        | Unsichere Speicherung von Zugangsdaten oder Secrets                                           | 2 (niedrig)        | 5 (sehr hoch)| 10           | 🟠 Hoch          | Verwendung von Azure Key Vault, keine Klartext-Speicherung, Zugriffsbeschränkungen         |
| R4        | Unerwartete Kosten durch fehlerhafte oder unkontrollierte Ressourcenerstellung                | 2 (niedrig)        | 3 (mittel)     | 6            | 🟡 Mittel        | Ressourcen mit Tags versehen, Budget-Alerts setzen, Testumgebung nutzen                   |
| R5        | Zeitverzug durch technische Komplexität oder externe Abhängigkeiten                           | 3 (mittel)         | 3 (mittel)   | 9            | 🟡 Mittel        | Realistische Planung, Pufferzeiten einbauen, regelmässige Status-Checks                   |

&nbsp; 

__SWOT-Analyse:__

Im Rahmen der Konzeptionsphase wurde eine SWOT-Analyse durchgeführt, um die Stärken, Schwächen, Chancen und Risiken des Projekts systematisch zu erfassen. Diese Analyse dient als Grundlage für strategische Entscheidungen im weiteren Verlauf der Arbeit.

![SWOTAnalyse](img/SWOTAnalyse.png)  
*Screenshot von meiner SWOT-Analyse aus data/SWOT_Analyse.xlsx.*

---

# 3 Projektplan

Für die Semesterarbeit wurde bewusst kein traditioneller Gantt-Projektplan als Hauptplanungsinstrument verwendet, da die Umsetzung vollständig nach dem SCRUM-Framework erfolgt. Dieses Vorgehen ermöglicht eine iterative und flexible Arbeitsweise, wodurch sich der Projektplan im Verlauf der Arbeit dynamisch anpassen kann. Die einzelnen Aufgaben wurden als User Stories definiert und in fünf Sprints gegliedert, wobei jeder Sprint ein klar formuliertes Ziel verfolgt.

**Der Zeitplan für die Projektsprints sieht wie folgt aus:**

| Sprint   | Titel                             | Zeitraum                | Ziel                                                                                                                  |
|----------|-----------------------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Sprint 0 | Setup und Planung                 | 31.10.2025 – 06.11.2025 | Projektinitialisierung (GitLab, Jira, Camunda, Azure-Setup, Backlog-Erstellung)                                       |
| Sprint 1 | Process Design (BPMN)             | 07.11.2025 – 27.11.2025 | Modellierung des Subscription Order Prozesses in Camunda (BPMN), Definition der Prozesslogik und Genehmigungsstruktur |
| Sprint 2 | Azure Integration                 | 28.11.2025 – 18.12.2025 | Technische Integration zwischen Camunda und Azure (REST‑API / CLI / IaC), Test der Subscription-Erstellung            |
| Sprint 3 | End-to-End Workflow               | 19.12.2025 – 08.01.2026 | Vollständiger End-to-End-Durchlauf des Prozesses, Logging, Fehlerbehandlung, Stabilisierung                           |
| Sprint 4 | Finalisierung und Nachbearbeitung | 09.01.2026 – 28.01.2026 | Abschlussarbeiten, Dokumentation, Präsentationsvorbereitung, Lessons Learned                                          |

&nbsp;

Die folgende Gantt-Übersicht visualisiert die Sprint-Planung und die zugehörigen Releases (MVP[^34], MLP[^35], MMP[^36]). Das Diagramm wird direkt im README als Mermaid gepflegt und ist konsistent mit der obigen Tabelle.

```mermaid
gantt
  title Gantt Chart
  dateFormat YYYY-MM-DD

  section Sprints
  Sprint 0 :crit, sprint0, 2025-10-31, 2025-11-06
  Sprint 1 :sprint1, 2025-11-07, 2025-11-27
  Sprint 2 :sprint2, 2025-11-28, 2025-12-18
  Sprint 3 :sprint3, 2025-12-19, 2026-01-08
  Sprint 4 :sprint4, 2026-01-09, 2026-01-28

  section Releases
  MVP :crit, mvp, 2025-11-27, 1d
  MLP :crit, mlp, 2025-12-18, 1d
  MMP :crit, mmp, 2026-01-08, 1d
```

*Gantt‑Übersicht der Sprints, konsistent mit der Tabelle oben, wird direkt via Mermaid im Repository gepflegt.*

Datenbasis: siehe [data/Gantt_Chart.csv](data/Gantt_Chart.csv).

&nbsp;

**Release-Planung:**

Die Release-Planung orientiert sich an den definierten Epics und den jeweiligen Sprints. Von Sprint 1 bis 3 werden die Releases schrittweise entwickelt. Beginnend mit dem Minimum Viable Product (MVP), gefolgt vom Minimum Lovable Product (MLP) und abschliessend dem Minimum Marketable Product (MMP). Diese stufenweise Umsetzung stellt sicher, dass das Projekt kontinuierlich lauffähige Ergebnisse liefert, die schrittweise erweitert und optimiert werden können.

**Jira Timeline:**

Zur Planung des Projektablaufs wird in Jira die Timeline verwendet. Diese dient dazu, eine Übersicht und zeitliche Strukturierung der User Stories zu erhalten. Änderungen können flexibel vorgenommen werden, was eine sofortige Anpassung des Plans ermöglicht. Die Jira-Timeline visualisiert diese Änderungen unmittelbar und ermöglicht so einen optimalen Überblick über den Projektverlauf.

Die Jira Timeline kann über folgenden Link aufgerufen werden: [Jira Timeline](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67/timeline)

![JiraTimline](img/JiraTimeline.png)
*Screenshot der Timeline in Jira.*

Die Timeline bietet einen strukturierten Überblick über alle geplanten Sprints. Änderungen an Tasks oder User Stories werden in Echtzeit sichtbar, was die Visualisierung des Projektfortschritts vereinfacht und die agile Planung transparent macht.

&nbsp;

## 3.1 Product Roadmap

Die Product Roadmap zeigt die übergeordnete Planung und Entwicklungsrichtung des Projekts über die gesamte Dauer der Semesterarbeit hinweg.
Sie dient als Leitfaden für die Umsetzung der definierten Releases (MVP, MLP, MMP) und ist eng an die Sprint-Struktur des SCRUM-Frameworks angelehnt.
Da das Projekt iterativ aufgebaut ist, können Anpassungen während der Umsetzung jederzeit vorgenommen werden, um flexibel auf neue Erkenntnisse und Herausforderungen zu reagieren.

Sprint 0 und Sprint 4 sind in der Roadmap nicht aufgeführt, da in diesen Sprints kein Produkt bzw. Release entstehen wird.

__Übersicht der Releases:__

| Release                          | Zeitraum (Sprint) | Ziel / Inhalt                | Hauptfokus                                                                                                                  |
|----------------------------------|-------------------|------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| MVP (Minimum Viable Product)     | Sprint 1          | Grundlegende Architektur und Funktionsfähigkeit des automatisierten Bestellprozesses mit Camunda. Einrichtung der Entwicklungsumgebung, Definition der Systemarchitektur und Umsetzung eines lauffähigen Prototyps zur automatisierten Erstellung von Azure Subscriptions. | Funktionsfähigkeit, Architektur, Basisprozess |
| MLP (Minimum Lovable Product)    | Sprint 2          | Erweiterung des MVP um zusätzliche Funktionalitäten, wie erweiterte Governance-Tags, Prozessoptimierungen und Benutzerfreundlichkeit. Der Prozess soll robust und nachvollziehbar sein und sich leicht erweitern lassen. | Nutzerfreundlichkeit, Stabilität, Governance |
| MMP (Minimum Marketable Product) | Sprint 3          | Fertigstellung des Projekts mit Fokus auf Einsatzfähigkeit im Betrieb. Finalisierung der Dokumentation, Tests, Optimierung der Endlösung. | Produktionsreife, Abschluss           |

&nbsp;

## 3.2 Definition of Ready (DoR)

Die Definition of Ready[^24] legt fest, welche Voraussetzungen eine User Story erfüllen muss, damit sie ins Sprint Backlog aufgenommen werden kann. Die DoR Kriterien stellen sicher, dass die User Story technisch planbar, fachlich verstanden und innerhalb des Sprint-Zeitrahmens realistisch Umsetzbar ist. Im Rahmen der Semesterarbeit dient die DoR zudem als Qualitätssicherung für die korrekte Vorbereitung jeder User Story.

* __Inhaltliche Anforderungen:__ Die User Story enthält eine klare Beschreibung nach dem im Scrum Framework definierten Schema und beschreibt den fachlichen oder technischen Mehrwert für das Projekt. Die Akzeptanzkriterien wurden definiert und die User Story trägt messbar zu den übergeordneten Zielen der Semesterarbeit bei. 

* __Technische Anforderungen:__ Alle technischen Abhängigkeiten wurden identifiziert. Externe Abhängigkeiten und benötigte Ressourcen sind, falls erforderlich dokumentiert. Potenzielle Risiken und Blocker wurden erkannt und, sofern möglich, vorab behoben.

* __Planbarkeit:__ Die User Story ist so zugeschnitten, dass sie innerhalb eines Sprints abgeschlossen werden kann. Sie wurde bei Bedarf in Tasks oder Subtasks unterteilt, der Aufwand wurde in Story Points geschätzt und die Priorität über das MVP/MLP/MMP-Label definiert. Die Story wurde im Sprint Planning besprochen.

Die Definition of Ready gilt einheitlich für alle User Stories im Projekt und wird nicht individuell in die Beschreibung eingefügt.

&nbsp;

## 3.3 Definition of Done (DoD)

Die Definition of Done[^23] beschreibt die Kriterien, die erfüllt sein müssen, damit eine User Story als vollständig abgeschlossen gilt. Sie stellt sicher, dass alle fachlichen, technischen und dokumentarischen Anforderungen erfüllt sind.

* __Umsetzung der Anforderungen:__ Alle Akzeptanzkriterien der User Story wurden vollständig umgesetzt, die Funktionalität wurde getestet und erfüllt den definierten Zweck.

* __Validierung und Qualitätssicherung:__ Funktionale Tests oder manuelle Überprüfungen wurden durchgeführt. Mögliche Probleme oder Abweichungen wurden analysiert und behoben.

* __Dokumentation und Nachvollziehbarkeit:__ Alle Ergebnisse, Entscheidungen und technischen Schritte sind in der Projektdokumentation festgehalten. Änderungen im Repository sind sauber beschrieben, nachvollziehbar versioniert und mit Jira verknüpft.

* __Abnahme und Integration:__ Die User Story wurde im Rahmen der Sprint Review vorgestellt, akzeptiert und in Jira auf Done gesetzt. Falls relevant, wurde die Lösung in das Gesamtprojekt integriert.

Im Jira-Projekt ist eine Automation Rule hinterlegt, die beim Anlegen neuer User Stories automatisch die DoD-Kriterien in das Beschreibungsfeld einfügt. Dadurch wird sichergestellt, dass alle Stories nach denselben Qualitätsmassstäben umgesetzt und überprüft werden.


&nbsp;

## 3.4 Projekt Sprints

### 3.4.1 Sprint 0

Der Sprint 0 bildet den Startpunkt für das gesamte Projekt. In dieser Phase werden die grundlegenden Strukturen, Tools und Rahmenbedingungen geschaffen, damit in den folgenden Sprints effizient gearbeitet werden kann. Neben den technischen Setups werden auch organisatorische und formelle Grundlagen gelegt. Dazu zählen die Erstellung der Projektorganisation, die Einleitung mit Zieldefinition sowie die Risikoanalyse mit entsprechenden Gegenmassnahmen. Diese Elemente bilden das methodische Fundament, um das Projekt nachvollziehbar zu strukturieren und mögliche Herausforderungen frühzeitig zu erkennen. Ziel dieses Sprints ist es, am Ende alle notwendigen Vorbereitungen abgeschlossen zu haben, damit die eigentliche Arbeit, das modelieren und automatisieren des Subscription Bestellprozesses ab Sprint 1 reibungslos starten kann.

__Sprint Planning:__  

Bevor das eigentliche Sprint Planning starten konnte, mussten zuerst die grundlegenden Tools eingerichtet werden. Dazu gehörten insbesondere Jira für die Sprintplanung und das Task-Management sowie GitLab für die Versionsverwaltung und Dokumentation. Erst nachdem diese Basis geschaffen war, konnte mit der eigentlichen Planung des Sprints begonnen werden.

Im nächsten Schritt wurden die Sprints im Jira-Board definiert und das Product Backlog mit den erstellten User Stories befüllt. Einige dieser Stories wie beispielsweise [Jira Project Setup](https://marlon-burri.atlassian.net/issues?filter=-7&jql=status%20%3D%20Done%20ORDER%20BY%20updated%20DESC&selectedIssue=S2M-12) wurden direkt auf Done gesetzt, da sie bereits vor Beginn des Sprint Plannings abgeschlossen waren.

Da im Rahmen dieser Semesterarbeit nur eine Person das gesamte Scrum-Team bildet, entfällt ein separates Backlog Refinement. Stattdessen erfolgt die Schätzung der Story Points direkt im Sprint Planning. Zur Aufwandschätzung wurde die Fibonacci-Sequenz verwendet, um die Komplexität der einzelnen User Stories besser vergleichbar zu machen. Dies ist das erste Mal, dass ich diese Methode anwende, da ich im beruflichen Umfeld bisher mit Stundenschätzungen gearbeitet habe.

Der Sprint 0 wurde bewusst als kürzerer Sprint geplant und dauert eine Woche, vom __31. Oktober__ bis __6. November 2025__. In dieser Zeit werden sämtliche organisatorischen und technischen Vorbereitungen getroffen, damit in den folgenden zweiwöchigen Sprints nahtlos mit der eigentlichen Umsetzung des Projekts gestartet werden kann.

![Sprint0Planning](./img/Sprint0Planning.png)
*Screenshot von meinem Sprint 0 Backlog in Jira.*

__Sprint Review:__ 

Von der Projektmanagement-Lehrperson Projektleiter wurde gewünscht, dass zu jedem Sprint ein kurzes Sprint-Review-Video aufgenommen wird und im entsprechenden Teams Channel gepostet wird. In diesem Video wurde jeweils gezeigt, welche Arbeiten im Sprint umgesetzt wurden und wie sich das Projekt seit dem Start weiterentwickelt hat.

Zusammenfassend wurden im Sprint 0 alle notwendigen Vorbereitungen getroffen, damit im ersten produktiven Sprint unmittelbar mit der technischen Umsetzung begonnen werden konnte. Dazu gehörten insbesondere das Setup der benötigten Tools, die Einrichtung relevanter Automatismen und die Erstellung der grundlegenden Dokumentation. Zusätzlich wurde zu Projektbeginn eine Risikoanalyse durchgeführt, um potenzielle Risiken frühzeitig zu identifizieren und geeignete Gegenmassnahmen zu definieren.

Insgesamt war der Sprint 0 jedoch sehr erfolgreich. Alle Sprintziele wurden erreicht, und sämtliche User Stories konnten termingerecht abgeschlossen werden. Mit dem Abschluss dieses ersten Sprints wurde eine stabile Grundlage für den weiteren Projektverlauf geschaffen. Ich bin gespannt, wie sich die Arbeit im weiteren Verlauf entwickelt und welche Herausforderungen und Lernmomente noch auf mich zukommen werden.

Abgeschlossene User Stories:  

* [S2M-12, Jira Project Setup](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-12)✅-DONE
* [S2M-6, Gitlab Repository Setup](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-6)✅-DONE
* [S2M-17, Sprint Definition and Backlog](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-17)✅-DONE
* [S2M-13, Automation Rule for User Story Structure](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-13)✅-DONE
* [S2M-20, Title Image Generation](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-20)✅-DONE
* [S2M-18, Documentation Structure](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-18)✅-DONE
* [S2M-19, Folder Structure and Project Assets](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-19)✅-DONE
* [S2M-40, Project Introduction and Organizational Setup](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-40)✅-DONE
* [S2M-41, Risk Assessment and Mitigation Planning](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-41)✅-DONE

![Sprint0Review](img/Sprint0Review.png)  
*Screenshot von meiner Timeline nach dem Sprint 0.*

__Risikoverlauf Sprint 0:__

- Ausgangslage: R2/R3 hoch (Auth und Secret-Handling unklar), R4/R5 mittel, R1 mittel.
- Massnahmen: Risikoanalyse erstellt, erste BPMN-Validierung geplant, Budget-Alerts und Testumgebung vorbereitet, Pufferzeiten im Plan berücksichtigt.
- Score-Änderungen: keine.

&nbsp;

__Sprint Retrospective:__ 

Die Sprint Retrospective habe ich mithilfe eines vorbereiteten Miro-Board-Templates durchgeführt, basierend auf der Methode Mad, Sad, Glad. Diese Variante eignet sich meiner Meinung nach besonders gut, da sie eine einfache und kompakte Möglichkeit bietet, sowohl positive als auch negative Aspekte des Sprints festzuhalten. Das Template unterstützt eine klare Reflexion und ist gleichzeitig sehr übersichtlich, was die Nachbearbeitung erleichtert.

Für mich war es zunächst etwas ungewohnt, die Story Points nach den Fibonacci-Zahlen zu schätzen, da ich es aus dem Betrieb gewohnt bin, den Aufwand in Stunden zu bestimmen. Es erfordert ein gewisses Umdenken, da man nicht mehr direkt in Zeit, sondern in Komplexität und relativen Aufwand denkt. Mit etwas Übung gewöhnt man sich bestimmt daran.

Ein Punkt, den ich künftig definitiv optimieren möchte, betrifft die Erstellung von Screenshots für die Dokumentation. Um bestimmte Screenshots des Projektmanagements (z. B. Backlog oder Timeline) zu erstellen, musste ich das Backlog teilweise auf den ursprünglichen Stand zurücksetzen. Dadurch wurde die Statistik in der Burndown Chart verfälscht. Das ist zwar nicht gravierend, hätte sich aber mit einer saubereren Planung vermeiden lassen.

![Sprint0Retro](img/Sprint0Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 0.*

__Lessons Learned:__

- **Agile Schätzung ist iterativ:** Story Points nach Fibonacci zu schätzen erfordert Übung. Mit jedem Sprint wird die Schätzgenauigkeit besser, da man ein besseres Gefühl für die eigene Velocity entwickelt.
- **Automatisierung spart Zeit:** Die Jira Automation Rule für User Story Struktur hat sich als wertvoll erwiesen und reduziert manuelle Verwaltungsaufgaben erheblich.
- **Definition of Ready und Definition of Done sind essentiell:** Klare Kriterien für Story-Aufnahme und -Abschluss führen zu besseren Ergebnissen und weniger Nachbearbeitung.
- **Dokumentation parallel zur Umsetzung planen:** Screenshots sollten bereits bei der Umsetzung entstehen, nicht erst nachträglich. Dies erspart Fehler in Burndown-Charts und ist weniger zeitaufwändig.

&nbsp;

### 3.4.2 Sprint 1

Der Sprint 1 ist der erste produktive Sprint der Semesterarbeit, in dem am Ende ein erster Release in Form des Minimum Viable Product (MVP) erwartet wird. In diesem Sprint beginnt die eigentliche Umsetzung, und es werden die ersten Schritte zur Bereitstellung des Produktes vorgenommen. Einige Aufgaben wie die SWOT-Analyse oder das Gantt-Diagramm mussten noch nachträglich ergänzt werden, da deren Notwendigkeit erst nach Abschluss des Sprint 0 für mich klar wurde.

Das Hauptziel dieses Sprints besteht darin, die Camunda-Umgebung erfolgreich bereitzustellen und einen ersten Entwurf des Bestellprozesses zu erstellen. Damit wird die Grundlage für die weitere Ausarbeitung des Systems und die kommenden Sprints gelegt.

__Sprint Planning:__

Wie vor jedem Sprint mussten zunächst die User Stories aufbereitet werden, damit sie die DoR-Kriterien erfüllen und offiziell in den Sprint aufgenommen werden dürfen. Dazu gehört auch die Schätzung der Story Points anhand der Fibonacci-Zahlen. Dieses Mal wurde die User Story [Gantt-Chart](https://marlon-burri.atlassian.net/browse/S2M-53) als mittelmässig eingestuft und mit zwei Story Points bewertet. Im Gegensatz zum vorherigen Sprint vergebe ich nun 2 statt 5 Story Points für eine mittelgrosse Story, da mir die Gesamtzahl der Story Points im Sprint 0 rückblickend etwas zu hoch und dadurch unrealistisch erschien.

Letztlich werden Story Points hauptsächlich dazu genutzt, um die Velocity zu messen, also wie viele Story Points ein Team durchschnittlich pro Sprint bewältigt. Für meine Semesterarbeit ist eine Anpassung dieses Wertes nicht kritisch, sondern eher ein hilfreicher Lernprozess, da ich mich dadurch schrittweise an realistische Schätzmethoden im agilen Arbeiten herantaste.

Der Sprint 1 erstreckt sich vom __7. November__ bis zum __27. November 2025__ und dauert damit eine Woche länger als Sprint 0. Das Ziel des Sprints besteht, wie zuvor beschrieben, darin, ein Minimum Viable Product (MVP) zu entwickeln, welches den ersten funktionsfähigen Entwurf des Bestellprozesses enthält.

![Sprint1Planning](./img/Sprint1Planning.png)
*Screenshot von meinem Sprint 1 Backlog in Jira.*

__Sprint Review:__

Im Sprint Review Video wurde gezeigt, welche Arbeiten im Verlauf des Sprints umgesetzt wurden und ob die zu Beginn definierten Ziele erreicht werden konnten. Das Sprint Ziel konnte vollständig erfüllt werden. Das Grundkonzept des Bestellprozesses wurde erfolgreich modelliert und anschliessend in der mit Terraform bereitgestellten Infrastruktur auf Azure deployed. Dadurch steht nun ein lauffähiger Prozess zur Verfügung, der als solide Basis für weitere Ausbaustufen dient.

Alle für diesen Sprint geplanten User Stories konnten erfolgreich abgeschlossen werden. Die gewählte Schätzung der Story Points erwies sich im Rückblick als angemessen, da der tatsächliche Aufwand in einem guten Verhältnis zur geplanten Komplexität stand. Besonders die Reduktion der Story Points im Vergleich zu Sprint 0 hat sich klar bewährt. Sie führte zu einer realistischeren Planung und verbesserte gleichzeitig die Übersichtlichkeit über den Sprintumfang.

Zusammenfassend konnte Sprint 1 erfolgreich abgeschlossen werden. Das entwickelte MVP bildet eine robuste Grundlage für die kommenden Iterationen, und die gesammelten Erfahrungen im Bereich Aufwandsschätzung und Backlog-Qualität tragen wesentlich zur kontinuierlichen Verbesserung des gesamten Entwicklungsprozesses bei.

Abgeschlossene User Stories:  

* [S2M-21, Camunda Setup](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-21)✅-DONE
* [S2M-39, Solution Design and Concept Draft](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-39)✅-DONE
* [S2M-42, High-Level Architecture Definition](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-42)✅-DONE
* [S2M-52, Product Roadmap](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-52)✅-DONE
* [S2M-53, Gantt-Chart](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-53)✅-DONE
* [S2M-54, SWOT-Analyse](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-54)✅-DONE
* [S2M-70, Feedback Einzelbesprechung](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-70)✅-DONE

![Sprint1Review](img/Sprint1Review.png)  
*Screenshot von meiner Timeline nach dem Sprint 1.*

__Risikoverlauf Sprint 1 (MVP Release):__

- Änderungen: R1 sinkt durch BPMN-Validierung, R5 sinkt dank realistischeren Schätzungen, R4 unverändert, R2/R3 bleiben hoch, da Azure-Auth noch ohne Managed Identity läuft.
- Massnahmen: Validierungsregeln ins Modell aufgenommen, IaC-Pipelines mit Service Principal für GitLab etabliert, ACR-Zugriff über Managed Identity vorbereitet, Story-Point-Schätzungen angepasst.
- Score (alle Risiken):

| Risiko | Beschreibung | Score vorher | Score nachher | Status |
|--------|--------------|--------------|---------------|--------|
| R1 | Fehlerhafte Modellierung oder Automatisierung im Camunda-Prozess führt zu falscher Ausführung | 4 🟢 | 3 🟢 | ↓ |
| R2 | Fehlende oder fehlerhafte Authentifizierung gegenüber Azure | 10 🟠 | 10 🟠 | → |
| R3 | Unsichere Speicherung von Zugangsdaten oder Secrets | 10 🟠 | 10 🟠 | → |
| R4 | Unerwartete Kosten durch fehlerhafte oder unkontrollierte Ressourcenerstellung | 6 🟡 | 6 🟡 | → |
| R5 | Zeitverzug durch technische Komplexität oder externe Abhängigkeiten | 9 🟡 | 5 🟡 | ↓ |

&nbsp;

__Sprint Retrospective:__ 

Für diesen Sprint habe ich für die Retrospektive erneut die Mad, Sad, Glad Methode gewählt, da ich diese Methode bereits im ersten Sprint als sehr strukturiert und übersichtlich empfunden habe. Wie schon in Sprint 0 kam auch dieses Mal wieder das entsprechende Miro-Template zum Einsatz.

Ein Punkt, der mich etwas geärgert hat war, dass ich es erneut nicht geschafft habe, die notwendigen Screenshots für die Dokumentation bereits vor der Umsetzung der einzelnen User Stories zu erstellen. Das ist ein Prozessschritt, den ich künftig definitiv verbessern muss, auch wenn mir die technischen Aufgaben deutlich mehr Freude bereiten, gehört eine saubere Dokumentation nun einmal genauso dazu. Zusätzlich stellte sich die Bereitstellung des Docker Containers in Azure als mühsamer heraus als erwartet. Die neu eingeführten Rate Limits von Docker Hub führten zu Problemen beim Deployen der Container, sodass ich auf einen Workaround zurückgreifen musste, was zusätzliche Zeit kostete.

Trotz dieser Herausforderungen gab es jedoch mehrere Glad-Momente, die den Sprint sehr positiv geprägt haben. Besonders erfreulich war die vollständige Umsetzung der gesamten Infrastruktur als Code, was einen wichtigen Meilenstein im Projekt darstellt und die Zukunftsfähigkeit der Lösung deutlich erhöht. Ein weiterer grosser Erfolg war die Fertigstellung des MVP, das nun als funktionierender Grundbaustein des Bestellprozesses dient. Zudem zeigte sich, dass die Schätzung der Story Points dieses Mal deutlich realistischer und präziser war, was meinen Lernfortschritt im agilen Arbeiten klar widerspiegelt.

Insgesamt war dieser Sprint eine gute Mischung aus technischen Herausforderungen, erkannten Verbesserungspotenzialen und greifbaren Erfolgen, die das Projekt als Ganzes spürbar vorangebracht haben.

![Sprint1Retro](img/Sprint1Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 1.*

__Lessons Learned:__

- **Realistische Story Point Schätzung:** Die Reduktion der Story Points im Vergleich zu Sprint 0 hat sich bewährt und führt zu verlässlicheren Planungen. Die Velocity ist aussagekräftiger als absolute Zahlen.
- **Infrastructure as Code ist ein Game Changer:** Die vollständige Automatisierung der Infrastruktur-Provisioning erhöht Nachvollziehbarkeit, Reproduzierbarkeit und Wartbarkeit erheblich.
- **Externe Abhängigkeiten (Docker Hub Rate Limits) erkennen und planen:** Technische Constraints wie Docker Hub Rate Limits sollten frühzeitig identifiziert werden. Ein Umstieg auf Azure Container Registry war die richtige Entscheidung.
- **MVP-Definition schärft den Fokus:** Eine klare Definition des Minimum Viable Products hilft dabei, sich auf essenzielle Features zu konzentrieren und Overengineering zu vermeiden.
- **Dokumentation sollte parallel erfolgen:** Nachträgliche Screenshot-Erstellung ist fehleranfällig. Screenshots sollten während der Umsetzung erstellt werden.

&nbsp;

### 3.4.3 Sprint 2

Im Sprint 2 liegt der Fokus auf der technischen Integration zwischen der Camunda-Instanz und Azure. Dabei werden die vorhandenen Schnittstellen geprüft, sowohl für das Frontend in Form eines Bestellformulars als auch für die automatisierte Bereitstellung einer Subscription über Camunda. 

Ziel ist es, bis zum Ende des Sprints ein vollständig funktionsfähiges Minimum Lovable Product (MLP) bereitzustellen, das den bestehenden Bereitstellungsprozess verbessert. Das Sprintziel gilt als erreicht, sobald die Integration zuverlässig funktioniert, erste End-to-End-Tests erfolgreich durchgeführt wurden und bestätigt ist, dass die API-Schnittstellen wie erwartet arbeiten und der Gesamtprozess grundsätzlich abgeschlossen werden kann.

__Sprint Planning:__

Wie üblich wurden die User Stories zu Beginn des Sprints gemäss den DoD-Kriterien aufbereitet, sodass sie ins Sprint Backlog aufgenommen werden konnten. Die Story Points wurden erneut anhand der Fibonacci-Skala geschätzt. Insgesamt umfasst der Sprint 15 Story Points, was in etwa der Planung der vorherigen Sprints entspricht. Sprint 2 läuft vom __28. November__ bis zum __18. Dezember 2025__ und dauert somit rund drei Wochen. Ziel ist es, bis zum Sprintende ein Minimum Lovable Product (MLP) fertigzustellen.

![Sprint2Planning](./img/Sprint2Planning.png)
*Screenshot von meinem Sprint 2 Backlog in Jira.*

__Sprint Review:__

Im zweiten Sprint lag der Fokus auf der technischen Integration zwischen Camunda und Azure, und dieses Ziel konnte vollständig erreicht werden. Im Sprint Review Video wurde eine kurze Demo des Bestellablaufs gezeigt, in der sowohl der aktuelle Stand des Frontends als auch der End-to-End-Prozess mit Genehmigungsschritt und Bestätigungs-E-Mail am Ende des Prozesses gut zu sehen sind. Damit konnte das MLP erfolgreich und mit gutem Gewissen released werden. Der Bestellprozess bietet definitiv noch Verbesserungspotenzial, stellt aber bereits eine solide und vor allem funktionierende Basis dar, auf der weiter aufgebaut werden kann. Eine produktive Nutzung ist zum jetzigen Zeitpunkt meiner Meinung nach noch nicht gegeben, was jedoch auch nicht das Ziel des MLP-Releases war.

Alle geplanten User Stories konnten erfolgreich abgeschlossen werden. Das Schätzen der Story Points fällt mir zunehmend leichter, was sich positiv auf die Planung auswirkt. Insgesamt bin ich sehr zufrieden mit dem bisherigen Projektfortschritt. Es gibt nun etwas Greifbares, das man sehen, testen und weiterentwickeln kann.

Abgeschlossene User Stories:  

* [S2M-74, Test provisioning of Azure subscriptions with CLI](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-74)✅-DONE
* [S2M-75, Implement REST API integration between Camunda and Azure](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-75)✅-DONE
* [S2M-86, Execute Azure CLI commands via Camunda workflow](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-86)✅-DONE
* [S2M-91, Test subscription provisioning through Camunda automation](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-91)✅-DONE
* [S2M-97, Validate input fields from the subscription request form](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-97)✅-DONE

![Sprint2Review](img/Sprint2Review.png)  
*Screenshot von meiner Timeline nach dem Sprint 2.*

__Risikoverlauf Sprint 2 (MLP Release):__

- Änderungen: R1 erreicht grün durch vollständige BPMN-Validierung und External-Task-Pattern, R2 sinkt leicht aber bleibt erhöht durch mehrschichtige Auth-Anforderungen, R3 sinkt dank verbessertem Credential-Management (ACR über Managed Identity), R4 bleibt unverändert mittel, R5 sinkt deutlich durch stabilen E2E-Prozess.
- Massnahmen: External-Task-Pattern mit Fehlerhandling umgesetzt, ACR mit Managed Identity für sichere Container-Ausführung etabliert, Service Principal für Pipeline-Auth weiterhin in Nutzung, E2E-Tests und Docker-Hub-Workaround via ACR eingeführt.
- Score (alle Risiken):

| Risiko | Beschreibung | Score vorher | Score nachher | Status |
|--------|--------------|--------------|---------------|--------|
| R1 | Fehlerhafte Modellierung oder Automatisierung im Camunda-Prozess führt zu falscher Ausführung | 3 🟢 | 2 🟢 | ↓ |
| R2 | Fehlende oder fehlerhafte Authentifizierung gegenüber Azure | 10 🟠 | 8 🟡 | ↓ |
| R3 | Unsichere Speicherung von Zugangsdaten oder Secrets | 10 🟠 | 8 🟡 | ↓ |
| R4 | Unerwartete Kosten durch fehlerhafte oder unkontrollierte Ressourcenerstellung | 6 🟡 | 6 🟡 | → |
| R5 | Zeitverzug durch technische Komplexität oder externe Abhängigkeiten | 5 🟡 | 4 🟢 | ↓ |

&nbsp;

__Sprint Retrospective:__ 

Für die Retrospektive wurde erneut die Mad, Sad, Glad Methode eingesetzt, um sowohl technische als auch methodische Aspekte des Sprints zu reflektieren.

Besonders positiv hervorzuheben ist die erfolgreiche Integration des Frontends sowie der stabile Einsatz des External Task Patterns, das sich im Zusammenspiel mit Camunda als sehr zuverlässig erwiesen hat. Zudem konnten E-Mail-Benachrichtigungen umgesetzt, eine sichere Credential-Verwaltung etabliert und das Minimum Lovable Product (MLP) erfolgreich released werden.

Herausfordernd waren vor allem technische Details im Bereich CORS- und CSRF-Handling sowie die Einschränkungen durch GitLab Runner Limits, welche zeitweise die Arbeit behinderten.

Rückblickend zeigte sich zudem, dass geplante Komponenten wie Azure Functions bewusst verworfen wurden und insbesondere das SMTP[^15]-Setup sowie das Credential-Management mehr Aufwand verursachten als ursprünglich angenommen. Diese Erkenntnisse liefern jedoch wertvolle Learnings für die kommenden Sprints, insbesondere im Hinblick auf Security, Integration und CI/CD-Planung.

![Sprint2Retro](img/Sprint2Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 2.*

__Lessons Learned:__

- **Keep it simple:** Nicht jede technische Möglichkeit ist notwendig. Camundas Native Features reichen aus und reduzieren Komplexität, Maintenance-Overhead und Kosten.
- **CI/CD-Ressourcen monitoren:** GitLab-Runner-Runtime sollte regelmässig überwacht werden. Ein Wechsel zu einem neuen Namespace hätte mit besserer Planung vermieden werden können.
- **CORS und Frontend-Integration benötigen sorgfältige Planung:** Frontend und Camunda-Container müssen in ihrer Kommunikation präzise abgestimmt werden, um CORS/CSRF-Probleme zu vermeiden.
- **End-to-End-Tests validieren die Architektur:** Erst durch E2E-Tests (Validierung → Prozess → Approval → Subscription-Erstellung → Email) werden Schnittstellen-Probleme erkannt und können gelöst werden.
- **External Task Pattern ist zuverlässig:** Die Entkopplung von Prozess-Engine (Camunda) und Ausführungs-Logik (Worker) ermöglicht robuste, fehlertolerante Verarbeitung mit klaren Retry-Mechanismen.

&nbsp;

### 3.4.4 Sprint 3

Im Sprint 3 steht die Stabilisierung des Bestellprozesses im Vordergrund. Nach den erfolgreichen Releases von MVP (Sprint 1) und MLP (Sprint 2) liegt der Fokus nun auf der Produktionsreife. Der Prozess soll durch Refactoring, Security-Verbesserungen und UI-Optimierungen auf ein Niveau gebracht werden, das einen zuverlässigen End-to-End-Durchlauf ohne kritische Fehler ermöglicht. Damit wird die Grundlage für das Minimum Marketable Product (MMP) geschaffen, das grundsätzlich für den Betriebseinsatz geeignet ist.

__Sprint Planning:__

Wie in den vorherigen Sprints wurden zunächst alle User Stories gemäss den DoR-Kriterien aufbereitet, sodass sie ins Sprint Backlog aufgenommen werden konnten. Die Story Points wurden erneut anhand der Fibonacci-Skala geschätzt. Für Sprint 3 wurden insgesamt vier User Stories eingeteilt, die gemeinsam zur Erreichung des Sprintziels beitragen.

Die User Stories umfassen die Verfeinerung des Bestellformulars mit erweiterter Validierung, das Refactoring der Python Worker-Struktur für bessere Wartbarkeit, die Optimierung der Terraform-Module sowie die vollständige Integration von Azure Key Vault für alle Secrets. Besonders die letztgenannte Story ist essentiell für die Produktionsreife, da sie die Sicherheitsanforderungen (siehe Risikoanalyse R2 und R3) adressiert und eine governance-konforme Secret-Verwaltung etabliert.

Sprint 3 erstreckt sich vom __19. Dezember 2025__ bis zum __8. Januar 2026__ und fällt damit teilweise in die Weihnachts- und Ferienzeit, was bei der Planung dementsprechend berücksichtigt wurden. Das Ziel des Sprints besteht darin, ein Minimum Marketable Product (MMP) zu entwickeln, das durch Stabilität, Sicherheit und Benutzerfreundlichkeit überzeugt und einen zuverlässigen End-to-End-Durchlauf gewährleistet.

![Sprint3Planning](./img/Sprint3Planning.png)
*Screenshot von meinem Sprint 3 Backlog in Jira.*

__Sprint Review:__

Der dritte Sprint befasste sich mit der Stabilisierung des Bestellprozesses. Ziel war es, die User Experience sowie die Handhabung des Bestellprozesses zu verbessern, um das Produkt möglichst betriebsnah und realistisch umzusetzen. Mit dem Ende des dritten Sprints wurde zudem das MMP (Minimum Marketable Product) released. Dieses stellt den letzten funktionalen Release dieser Arbeit dar. Nach diesem Release sollten keine grundlegenden oder schwerwiegenden Änderungen am Produkt mehr vorgenommen werden.

Die für den Sprint geplanten User Stories konnten bis auf eine abgeschlossen werden. Der Grund dafür lag jedoch nicht in technischen Schwierigkeiten oder unerwarteten Hindernissen, sondern darin, dass ich während des Sprints in den Ferien war und mir rückblickend zu wenig Zeit genommen habe. Dies ist jedoch nicht weiter tragisch, da es durchaus vorkommen kann, dass am Ende eines Sprints nicht alle User Stories abgeschlossen sind. Mir war es wichtig, dies transparent festzuhalten. Die nicht abgeschlossene User Story wurde daher automatisch in den nächsten und gleichzeitig letzten Sprint übernommen.

Abgeschlossene User Stories:

* [S2M-104, Refactor Python External Task Worker Structure](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-104)✅-DONE
* [S2M-105, Improve Infrastructure Modules and Variable Structure](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-105)✅-DONE
* [S2M-106, Use Azure Key Vault for all Secrets](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-106)✅-DONE


Nicht abgeschlossene User Stories:

* [S2M-103, Refine Subscription Order Form UI and Validation](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-103)❌-INCOMPLETE

![Sprint3Review](img/Sprint3Review.png)  
*Screenshot von meiner Timeline nach dem Sprint 3.*

__Risikoverlauf Sprint 3 (MMP Release):__

- Änderungen: R1 weiter gesunken und bleibt grün, R2 bleibt erhöht durch Mehrschicht-Auth-Komplexität, R3 sinkt deutlich auf Mittel durch Azure Key Vault Integration, R4 bleibt stabil mittel durch laufende Budget-Kontrolle, R5 sinkt auf niedrig durch bewährte Prozesse.
- Massnahmen: Azure Key Vault end-to-end integriert mit Managed Identity für Zugriff, Service Principal weiterhin für GitLab-Pipeline in Verwendung, Python-Worker refactored und Logging/Retry verbessert, Terraform-Module gehärtet, lokale Testpfade ergänzt um Pipeline-Laufzeiten abzufangen.
- Score (alle Risiken):

| Risiko | Beschreibung | Score vorher | Score nachher | Status |
|--------|--------------|--------------|---------------|--------|
| R1 | Fehlerhafte Modellierung oder Automatisierung im Camunda-Prozess führt zu falscher Ausführung | 2 🟢 | 1 🟢 | ↓ |
| R2 | Fehlende oder fehlerhafte Authentifizierung gegenüber Azure | 8 🟠 | 8 🟠 | → |
| R3 | Unsichere Speicherung von Zugangsdaten oder Secrets | 8 🟡 | 5 🟡 | ↓ |
| R4 | Unerwartete Kosten durch fehlerhafte oder unkontrollierte Ressourcenerstellung | 6 🟡 | 6 🟡 | → |
| R5 | Zeitverzug durch technische Komplexität oder externe Abhängigkeiten | 4 🟢 | 3 🟢 | ↓ |

&nbsp;

__Sprint Retrospective:__ 

Für die Retrospektive von Sprint 3 wurde erneut die Mad-Sad-Glad-Methode verwendet, um neben den technischen Ergebnissen auch persönliche Eindrücke und Prozess-Learnings zu reflektieren.

Positiv hervorzuheben ist, dass der End-to-End-Bestellprozess in diesem Sprint stabilisiert werden konnte und das External-Task-Pattern mit Camunda zuverlässig funktioniert. Die Integration von Azure Key Vault stellte einen wichtigen Schritt in Richtung Produktionsreife dar und führte zu einer deutlich verbesserten und sichereren Verwaltung von Secrets. Zudem konnten Infrastruktur- und Code-Strukturen durch gezieltes Refactoring klarer und wartbarer gestaltet werden.

Als weniger optimal wurde empfunden, dass die geplanten UI-Verbesserungen nicht vollständig abgeschlossen werden konnten. Dies lag nicht an technischen Problemen, sondern hauptsächlich an der verfügbaren Zeit während der Ferien. Rückblickend muss ich ehrlich sagen, dass ich mich teilweise stark motivieren musste, überhaupt an der Arbeit weiterzuarbeiten. Das würde ich bei einem nächsten Projekt definitiv anders angehen und Ferienzeiten entweder klar als abwesend blockieren oder gar nicht erst in einen Sprint einplanen. Dadurch blieb weniger Raum für Detailverbesserungen und Feinschliff an der Benutzeroberfläche.

Weitere Frustrationspunkte ergaben sich insbesondere durch die Runtime der GitLab-Pipeline. Grundsätzlich ist die Pipeline sehr sinnvoll, da sie sicherstellt, dass die gesamte Infrastruktur stets über Code definiert ist und manuelle Änderungen im Azure-Portal automatisch wieder vom Terraform-Code überschrieben werden. Für kleinere Tests oder schnelle Anpassungen erwies sich dieser Ansatz jedoch als zeitintensiv, da immer auf den vollständigen Pipeline-Durchlauf gewartet werden musste. Gegen Ende des Sprints begann ich deshalb, den Camunda-Container sowie den Python-Worker lokal zu bauen, um bestimmte Änderungen schneller testen zu können.

Dies wurde jedoch durch das zentrale Secret-Handling über GitLab Secrets und Azure Key Vault zusätzlich erschwert. Da der Zugriff auf diese Secrets über Managed Identities und die Pipeline geregelt ist, war ich faktisch stark auf die Pipeline angewiesen. Aus sicherheitstechnischer Sicht ist dieser Ansatz korrekt und sinnvoll, kostete in der Praxis jedoch viel Zeit und verlangsamte die Entwicklungszyklen spürbar.

Insgesamt sieht man jedoch, dass der gewählte technische Ansatz tragfähig ist und sich das Projekt auf einem stabilen Fundament befindet. Für zukünftige Sprints und Projekte ergibt sich jedoch die klare Erkenntnis, Zeitpuffer realistischer einzuplanen und Ferienzeiten stärker in die Sprint-Planung einzubeziehen oder diese bewusst vollständig auszuklammern.

![Sprint3Retro](img/Sprint3Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 3.*

__Lessons Learned:__

- **Ferienzeiten realistisch einplanen:** Abwesenheiten haben einen direkten Einfluss auf Fokus und Produktivität. Ferien sollten entweder vollständig aus der Sprint-Planung ausgeschlossen oder der Sprintumfang bewusst reduziert werden.

- **Zeit für UI-Feinschliff reservieren:** Technische Funktionalität ist schnell erreicht, ein gutes Nutzungserlebnis benötigt jedoch gezielt eingeplante Zeit für Testing und Detailverbesserungen.

- **CI/CD-Pipeline ist stabil, aber nicht immer entwicklerfreundlich:** Eine konsequent pipeline-gesteuerte Infrastruktur erhöht die Stabilität aber verlangsamt jedoch das Testen kleiner Änderungen. Ergänzende lokale Testpfade sollten früh eingeplant werden.

- **Zentrales Secret-Handling erhöht Sicherheit und Komplexität:** GitLab Secrets und Azure Key Vault mit Managed Identity sind sicher und sauber, erschweren jedoch lokales Development. Dieser Trade-off sollte bewusst akzeptiert und dokumentiert werden.

- **Architekturentscheidungen früh festlegen zahlt sich aus:** Das External Task Pattern und die klare Trennung von Orchestrierung und Ausführung haben sich als robust, wartbar und skalierbar erwiesen.

- **Transparenz ist Teil eines gesunden agilen Prozesses:** Nicht abgeschlossene User Stories sind kein Scheitern. Entscheidend ist die transparente Kommunikation der Gründe und die saubere Übernahme in den nächsten Sprint.

### 3.4.5 Sprint 4

Der vierte Sprint bildet den Abschluss dieser Semesterarbeit. Der Fokus liegt auf der Finalisierung des Projekts, dem abschliessenden End-to-End-Testing sowie der Vervollständigung und Überprüfung der gesamten Dokumentation. Ergänzend dazu werden sowohl eine technische als auch eine persönliche Reflexion erarbeitet. Ein weiterer zentraler Bestandteil dieses Sprints ist die Vorbereitung der Präsentation, welche einen wesentlichen Teil der Projektbewertung darstellt.

__Sprint Planning:__

Wie in den vorangegangenen Sprints wurden alle User Stories vor Sprintbeginn gemäss den Definition of Ready kriterien aufbereitet. Dadurch sind sämtliche Anforderungen, Abhängigkeiten und Akzeptanzkriterien klar definiert und ein strukturierter Start in den Sprint möglich. Die Schätzung der Story Points erfolgte erneut anhand der Fibonacci-Skala.

Inhaltlich konzentriert sich der Sprint auf den Projektabschluss sowie auf ein finales End-to-End-Testing des gesamten Bestellprozesses. Zusätzlich wurde die im vorherigen Sprint nicht abgeschlossene User Story in diesen Sprint übernommen. Diese befasst sich mit dem Versand eines Bestätigungs-E-Mails nach dem erfolgreichen Absenden des Bestellformulars.

Die Ergebnisse der Tests werden unabhängig vom Ausgang vollständig dokumentiert, um daraus gezielt Erkenntnisse für mögliche Weiterentwicklungen oder zukünftige Projekte abzuleiten.

Der Sprint läuft vom __9. Januar 2026__ bis zum __28. Januar 2026__, welches gleichzeitig das Abgabedatum der Arbeit sowie den Termin der Präsentation darstellt. Ziel des Sprints ist ein sauberer Projektabschluss mit einer stabilen Lösung und einer gut vorbereiteten Präsentation.

![Sprint4Planning](./img/Sprint4Planning.png)
*Screenshot von meinem Sprint 4 Backlog in Jira.*

__Sprint Review:__

Im vierten und letzten Sprint lag der Fokus auf dem erfolgreichen Abschluss des Projekts, dem finalen End-to-End-Testing sowie der Fertigstellung und Überprüfung der gesamten Dokumentation. Alle geplanten User Stories wurden erfolgreich abgeschlossen, inklusive der Vorbereitung und Finalisierung der Präsentation.

Der Bestellprozess ist nun vollständig implementiert und durchläuft alle Validierungen und Genehmigungsschritte zuverlässig. Insgesamt wurden 10 End-to-End-Testfälle mit einer Erfolgsquote von 90% durchgeführt, wobei alle Fehlerursachen dokumentiert wurden. Die Infrastruktur ist modular aufgebaut und folgt Best Practices für Infrastructure as Code mit Terraform.

Die Präsentation ist fertiggestellt und bereit für die Vorstellung. Das Projekt kann somit als voller Erfolg gewertet werden. Alle Ziele wurden erreicht, die Lösung ist stabil, dokumentiert und produktionsreif.
Ein Sprint-Review-Video wurde dieses Mal nicht aufgenommen, da die finale Präsentation bereits am Folgetag stattfindet und alle Ergebnisse dort live vorgestellt werden.

Abgeschlossene User Stories:

* [S2M-103, Refine Subscription Order Form UI and Validation](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-103)✅-DONE
* [S2M-107, Document Architecture](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-107)✅-DONE
* [S2M-108, Clean Up and Align Configuration Across Components](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-108)✅-DONE
* [S2M-109, Execute End-to-End Process Testing](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-109)✅-DONE
* [S2M-110, Complete and Proofread Project Documentation](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-110)✅-DONE
* [S2M-111, Write Technical and Personal Reflection](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-111)✅-DONE
* [S2M-112, Prepare Final Presentation](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-112)✅-DONE

__Risikoverlauf Sprint 4:__

- Änderungen: R1 bleibt niedrig durch stabile und bewährte Lösung, R2 sinkt deutlich auf niedrig nach vollständiger Auth-Härtung durch Service Principal (GitLab) und Managed Identity (ACR/Key Vault), R3 erreicht niedrig nach finaler Key Vault Zugriffskontrolle-Härtung, R4 sinkt leicht durch aktive Kostenkontrollen und Governance-Tags, R5 sinkt weiter auf niedrig durch erfolgreich dokumentierte E2E-Tests.
- Massnahmen: Abschluss-E2E-Tests durchgeführt und dokumentiert, Governance-Tags und Budget-Alerts verifiziert, Service Principal und Managed Identity produktionsreif dokumentiert, Key Vault Zugriffskontrolle gehärtet, Präsentations- und Doku-Checks abgeschlossen.
- Score (alle Risiken):

| Risiko | Beschreibung | Score vorher | Score nachher | Status |
|--------|--------------|--------------|---------------|--------|
| R1 | Fehlerhafte Modellierung oder Automatisierung im Camunda-Prozess führt zu falscher Ausführung | 1 🟢 | 1 🟢 | → |
| R2 | Fehlende oder fehlerhafte Authentifizierung gegenüber Azure | 8 🟠 | 4 🟢 | ↓ |
| R3 | Unsichere Speicherung von Zugangsdaten oder Secrets | 5 🟡 | 4 🟢 | ↓ |
| R4 | Unerwartete Kosten durch fehlerhafte oder unkontrollierte Ressourcenerstellung | 6 🟡 | 5 🟡 | ↓ |
| R5 | Zeitverzug durch technische Komplexität oder externe Abhängigkeiten | 3 🟢 | 2 🟢 | ↓ |

&nbsp;

__Sprint Retrospective:__ 

Die finale Phase des Projekts war von einigen Herausforderungen geprägt. Die Dokumentationsarbeit erwies sich als deutlich aufwändiger als erwartet. Besonders die Präsentationsvorbereitung und die Abschlussarbeiten parallel zum Testing zu koordinieren, war zeitlich sehr fordernd. Umso erfreulicher ist es, dass das Projekt insgesamt sehr erfolgreich abgeschlossen wurde. Alle Ziele wurden erreicht, die Lösung ist stabil, dokumentiert und produktionsreif. Die End-to-End-Tests verliefen erfolgreich und die gesamte Infrastruktur ist vollständig als Code abgebildet. Besonders stolz bin ich darauf, dass ich im Verlauf des Projekts viele neue Kompetenzen in den Bereichen CI/CD, Cloud Automation und agiles Arbeiten aufbauen konnte.

![Sprint4Retro](img/Sprint4Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 4.*

**Lessons Learned:**
- Eine kontinuierliche, parallele Dokumentation während der Entwicklung spart am Ende viel Zeit und Stress.
- Die enge Verzahnung von Testing, Infrastruktur und Prozessmodellierung ist entscheidend für eine stabile Lösung.
- Präsentationsvorbereitung und Abschlussarbeiten sollten frühzeitig begonnen werden, um unnötigen Zeitdruck zu vermeiden.

&nbsp;

---

# 4 Lösungsdesign

Dieses Kapitel fasst das Lösungsdesign zusammen, das im Rahmen der Produktentwicklung erarbeitet wurde. Es ist Teil des iterativen Entwicklungsprozesses und dokumentiert, wie Architektur, Prozesse und Entscheidungsgrundlagen Schritt für Schritt entstanden sind. Die beschriebene Lösung stellt daher einen aktuellen Zwischenstand dar, der in späteren Iterationen weiterentwickelt, angepasst oder verfeinert werden kann und nicht zwangsläufig die finale Umsetzung widerspiegelt.

## 4.1 Prozessteckbrief

Bevor ein Prozess in BPMN modelliert wird, ist es wichtig, ein strukturiertes Grundverständnis zu entwickeln. Ein Prozessteckbrief ist hierfür ein bewährtes Instrument das eine systematische Auseinandersetzung mit den wesentlichen Prozessaspekten ermöglicht. Dabei geht es nicht darum, bereits eine perfekte oder abschliessende Lösung zu definieren, sondern vielmehr darum, zentrale Aspekte wie Prozessziele, Kunden, Lieferanten, Inputs und Outputs frühzeitig zu klären und zu dokumentieren.

Diese strukturierte Erfassung schafft Klarheit über den Prozessumfang und macht mögliche Abhängigkeiten, Grenzen oder Herausforderungen bereits vor Beginn der technischen Modellierung sichtbar. Dadurch werden spätere Anpassungen minimiert und es wird sichergestellt, dass der Prozess sowohl fachlich als auch organisatorisch sauber eingeordnet ist. Dieses Vorgehen entspricht auch der Praxis in meinem Betrieb, wo vor jeder Prozessmodellierung ein solches Template-Formular ausgefüllt wird, um ein gemeinsames Grundverständnis im Team zu schaffen.

Für diese Arbeit wurde der Prozessteckbrief grafisch angepasst, damit er sich im Markdown-Format korrekt darstellen lässt. Inhaltlich folgt er jedoch den bewährten Prinzipien eines strukturierten Prozess-Steckbriefs und dient der Prozessvorbereitung und Klarheitsschaffung.

| Abschnitt | Inhalt |
|----------|--------|
| **Beschreibung / Zweck** | Der Prozess beschreibt die End-to-End-Bestellung einer Azure-Subscription durch einen Kunden. Er stellt sicher, dass alle notwendigen Metadaten erfasst, validiert und geprüft werden, bevor automatisiert eine neue Azure-Subscription erstellt wird. Der Prozess garantiert die Datenqualität (u. a. Kostenstelle, Institut) sowie die Governance-Vorgaben durch einen obligatorischen Approval-Schritt des Cloud-Teams. |
| **Prozess-Ziele** | **1. Validierte und governance-konforme Bestellung:** Eine Azure-Subscription wird nur erstellt, wenn alle Pflichtdaten korrekt sind und die Anfrage vom Cloud-Team genehmigt wurde.<br><br> **2. Vollständige Automatisierung:** Die Subscription-Erstellung erfolgt vollständig automatisiert über eine REST‑API innerhalb von ein paar Minuten nach Approval.<br><br> **3. Minimierung von Fehlbestellungen:** Ungültige Eingaben werden vor Prozessfortschritt erkannt und führen zu einer Fehlermeldung innerhalb des Prozesses und zu einem Rollback.<br><br> **4. Einheitliches Tagging:** Jede Subscription enthält automatisch generierte Tags (responsible, orgunit, initial_costcenter, environment, category). |
| **Start / Trigger** | Der Prozess startet, sobald ein Kunde das Online-Bestellformular absendet. |
| **Ende / Event** | **Erfolgreich:** Subscription erstellt → Bestätigung versendet. <br> **Fehlerfall:** Validierungsfehler oder Ablehnung → Fehlermeldung per Mail. |
| **Vorgelagerte Prozesse** | - Benutzeranfrage / Bedarfsermittlung im Institut <br> - Klärung der Kostenstelle und Verantwortlichkeiten intern beim Kunden |
| **Nachgelagerte Prozesse** | - Subscription-Governance anwenden (Policies, Budgets, RBAC) <br> - Lifecycle Management (Monthly Cost Review, Offboarding) <br> - Deployment von initialen Ressourcen (optional) |
| **Lieferanten (Inputgeber)** | **Kunde:** Formulardaten (Responsible, Institut, Kostenstelle, Purpose) <br> **Stammdaten-Datenbank:** Liste gültiger Institute <br> **Cloud Team:** Bewilligung / Ablehnung <br> **Azure API:** Erstellung der Subscription |
| **Input** | - Verantwortliche Person (Responsible) <br> - Institut (Dropdown) <br> - Kostenstelle <br> - Zweck / Environment / Tags <br> - Genehmigung des Cloud Teams |
| **Resultat / Output** | - Erfolgreich erstellte Azure-Subscription inkl. Tags <br> - Automatische Bestellbestätigung an Kunde <br> - Auditierbare Prozess- und Genehmigungshistorie |

&nbsp;

## 4.2 Bestellformular

Ein zentrales Element jedes Bestellprozesses ist das Bestellformular, über das die Prozess-Inputs strukturiert und vollständig aufgenommen werden. Das Bestellformular bildet die Schnittstelle zwischen dem Kunden und dem automatisierten Prozess und stellt sicher, dass alle im Prozessteckbrief definierten Eingabedaten korrekt erfasst werden.

Das entwickelte Formular basiert auf den im Prozessteckbrief identifizierten Input-Anforderungen und erfasst folgende Kerninformationen:
- **Responsible Person:** Die für die Subscription verantwortliche Person
- **Mail Adresse:** Die Mail Adresse der Verantwortlichen Person
- **Cost Center (Kostenstelle):** Eingabe der initialen Kostenstelle für Budgetzuordnung
- **Subscription Name:** Der Gewünschte Name der Subscription

Die Formularfelder sind auf die spätere Validierungslogik abgestimmt und stellen sicher, dass der Prozess nur mit vollständigen und plausiblen Daten gestartet wird. Im Sinne einer iterativen Entwicklung wurde zunächst ein funktionsfähiger Prototyp erstellt, der im Verlauf der Sprints schrittweise mit erweiterte Validierungen, Dropdown-Optionen und User-Experience-Verbesserungen ergänzt wird.

Das Formular wird als Camunda Embedded Form zusammen mit dem BPMN-Prozess deployed und ist direkt über die Camunda Tasklist bzw. über das Frontend zugänglich. Diese technische Umsetzung ermöglicht eine nahtlose Integration in den Gesamtprozess und stellt die Grundlage für den automatisierten End-to-End-Durchlauf dar.

![Beispielformular](./img/Sample_Order_Form.png)
*Ein Beispiel Bestellformular für den ersten Draft des Bestellprozesses.*

## 4.3 Architektur

Die Infrastruktur für die Camunda-Anwendung wird vollständig mit OpenTofu (Terraform)[^4] automatisiert aufgebaut und in Microsoft Azure bereitgestellt. Der gesamte Code ist modular[^32] aufgebaut und in diesem GitLab-Repository versioniert. Das Terraform State File wird zentral in einem Azure Blob Storage Container gespeichert, um eine konsistente und nachvollziehbare Verwaltung der Infrastruktur zu gewährleisten.

Die Camunda Container Instance ist über eine öffentliche IP-Adresse direkt aus dem Internet erreichbar. Diese bewusste Architekturentscheidung für die Entwicklungs- und Testumgebung vereinfacht das Setup erheblich, da weder ein Application Gateway noch VNet-Peering oder Private DNS Zones erforderlich sind. Der Container ist über den FQDN `camunda-dev-marlob.northeurope.azurecontainer.io` auf Port 8080 zugänglich.

Die Authentifizierung der Container Instance gegenüber der Azure Container Registry erfolgt über eine Managed Identity mit der Rolle `AcrPull`, wodurch keine Passwörter oder Secrets im Code hinterlegt werden müssen.

Für Entwicklungs- und Testzwecke wurde bewusst auf eine komplexere Private-IP-Architektur mit Application Gateway verzichtet. Diese Entscheidung reduziert Kosten, vereinfacht das Deployment und beschleunigt Iterationszyklen während der Entwicklung. In einem produktiven Szenario könnte die Architektur um ein Application Gateway mit WAF, Private Endpoints und zusätzliche Security-Layer erweitert werden, wie in der nachfolgenden Grafik ersichtlich:

&nbsp;

![Big_Picture](./img/Big_Picture.png)
*Konzeptionelle Architekturübersicht der Camunda-Infrastruktur in Azure. Die Abbildung zeigt eine mögliche Private-IP-Architektur mit Application Gateway und VNet-Peering. Die tatsächlich implementierte Lösung nutzt eine vereinfachte Public-IP-Konfiguration ohne Gateway und Peering. Details zur tatsächlichen Architektur sind in [infra/README.md](infra/README.md) dokumentiert.*

&nbsp;

## 4.4 Technischer Prozessablauf

Der automatisierte Bestellprozess für Azure Subscriptions ist als End-to-End-Workflow konzipiert, der verschiedene technische Komponenten nahtlos miteinander verbindet. Die folgende Darstellung dient als einfache visualisierung des Ablaufs aus Systemperspektive.

```mermaid
flowchart TD
    Start([Benutzer möchte eine Subscription]) --> Form["Bestellformular ausfüllen"]
    Form --> Validate["Serverseitige Validierung"]
    
    Validate --> ValidCheck{Daten gültig?}
    ValidCheck -->|Nein| Error1["Validierungsfehler"]
    ValidCheck -->|Ja| Process["Camunda Prozess starten"]
    
    Process --> Approval["Genehmigung Cloud-Team"]
    Approval --> ApprovalCheck{Genehmigt?}
    
    ApprovalCheck -->|Nein| Error2["Bestellung abgelehnt"]
    ApprovalCheck -->|Ja| CreateSub["Azure Subscription erstellen"]
    
    CreateSub --> Success["Subscription erfolgreich erstellt"]
    Success --> Notify["Bestätigung senden"]
    
    Error1 --> End([Prozess beendet])
    Error2 --> End
    Notify --> End

    style Start fill:#e1f5ff
    style Form fill:#e3f2fd
    style Validate fill:#fff3cd
    style Process fill:#e8f5e9
    style Success fill:#d4edda
    style Error1 fill:#f8d7da
    style Error2 fill:#f8d7da
    style Approval fill:#fff3cd
    style End fill:#e0e0e0
```

*Vereinfachter Ablauf des Azure Subscription Bestellprozesses.*

&nbsp;

**Hauptphasen des Prozesses:**

1. **Erfassung & Validierung:** Der Benutzer füllt das Bestellformular aus. Die eingegebenen Daten werden serverseitig validiert, bevor der eigentliche Prozess gestartet wird. Bei Fehlern wird keine Prozessinstanz angelegt.

2. **Genehmigung:** Nach erfolgreicher Validierung startet der Camunda-Prozess mit dem Prozess-Key `SubscriptionOrderProcess_Final`. Das Cloud-Team prüft die Anfrage und genehmigt oder lehnt sie ab. Dieser Schritt stellt sicher, dass nur berechtigte Subscriptions erstellt werden.

3. **Bereitstellung:** Bei Genehmigung wird ein External Task[^3] mit dem Topic `create-azure-subscription` ausgelöst. Der Worker-Container verarbeitet diesen Task asynchron, erstellt die Azure Subscription über die Azure Management API, wendet Governance-Tags an und sendet eine Bestätigung per E-Mail. Im SIMULATION_MODE[^27] wird eine Fake-ID verwendet (kostenlos, für Tests), im REAL_MODE erfolgt die echte Subscription-Erstellung mit Billing und Tagging.

Diese Architektur trennt Frontend, Validierung, Prozessorchestrierung und Azure-Integration sauber voneinander und ermöglicht flexible Anpassungen einzelner Komponenten.

## 4.5 IaC vs. Manuelle Bereitstellung

Im Rahmen der Konzeptionsphase wurde eine systematische Evaluation durchgeführt, um die optimale Methode für die Infrastrukturbereitstellung zu bestimmen. Zur Verfügung standen zwei Ansätze: die vollautomatisierte Bereitstellung mittels **Infrastructure as Code (IaC)** mit Terraform/OpenTofu oder die **manuelle Bereitstellung** über das Azure Portal. 

Um eine fundierte Entscheidung zu treffen, wurde eine **Nutzwertanalyse** angewendet. Diese Methode ermöglicht es, verschiedene Alternativen anhand definierter Kriterien zu bewerten und durch Gewichtung die für das Projekt relevantesten Aspekte hervorzuheben. Die Bewertung erfolgte auf einer Skala von 1 (schlecht) bis 5 (sehr gut).

__Bewertungskriterien und Gewichtung__

| Kriterium | Gewichtung | Begründung |
|-----------|-----------|------------|
| **Reproduzierbarkeit** | 25% | Infrastruktur muss konsistent und fehlerfrei wiederherstellbar sein. |
| **Zeitaufwand (Setup)** | 15% | Initiale Einrichtungszeit beeinflusst Projektstart. |
| **Zeitaufwand (Änderungen)** | 20% | Häufige Anpassungen im iterativen Entwicklungsprozess. |
| **Versionskontrolle** | 20% | Nachvollziehbarkeit von Änderungen ist essentiell für Governance. |
| **Fehleranfälligkeit** | 15% | Manuelle Fehler können zu Security-Problemen oder Ausfällen führen. |
| **Dokumentation** | 5% | Code als Dokumentation vs. manuelle Dokumentation. |

&nbsp;

__Nutzwertanalyse__

| Kriterium | Gewicht | IaC (Terraform) | Punkte | Gewichtet | Manuell (Portal) | Punkte | Gewichtet |
|-----------|---------|----------------|--------|-----------|------------------|--------|-----------|
| **Reproduzierbarkeit** | 25% | Vollständig automatisiert, identische Umgebungen garantiert. | 5 | 1.25 | Abhängig von manueller Dokumentation, fehleranfällig. | 2 | 0.50 |
| **Zeitaufwand (Setup)** | 15% | Hoch: Terraform-Module entwickeln, State-Backend einrichten. | 2 | 0.30 | Niedrig: Direkter Start im Portal möglich. | 4 | 0.60 |
| **Zeitaufwand (Änderungen)** | 20% | Niedrig: Code anpassen, Pipeline ausführen. | 4 | 0.80 | Hoch: Jede Änderung manuell durchklicken. | 2 | 0.40 |
| **Versionskontrolle** | 20% | Nativ: Jede Änderung ist in Git nachvollziehbar. | 5 | 1.00 | Nicht vorhanden: Änderungen müssen separat dokumentiert werden. | 1 | 0.20 |
| **Fehleranfälligkeit** | 15% | Niedrig: Code wird validiert, Peer-Review möglich. | 4 | 0.60 | Hoch: Tippfehler, vergessene Einstellungen, Copy-Paste-Fehler. | 2 | 0.30 |
| **Dokumentation** | 5% | Code ist selbstdokumentierend. | 5 | 0.25 | Separate Dokumentation erforderlich, oft veraltet. | 2 | 0.10 |
| **Gesamtpunktzahl** | 100% | - | - | **4.20** | - | - | **2.10** |

**Ergebnis:** IaC mit Terraform erreicht **4.20 von 5 Punkten**, während die manuelle Bereitstellung nur **2.10 Punkte** erzielt.

&nbsp;

__Vergleich der Ansätze__

| Aspekt | IaC | Manual |
|--------|-----|--------|
| **Stärken** | + Vollständig reproduzierbar<br>+ Git-basierte Versionierung<br>+ Idempotent & skalierbar<br>+ CI/CD-Integration | + Schneller Einstieg<br>+ Sofortige Feedback<br>+ Leicht zu debuggen |
| **Schwächen** | - Höhere Lernkurve<br>- Längeres initiales Setup | - Keine Reproduzierbarkeit<br>- Keine Audit-Trail<br>- Fehleranfällig<br>- Keine Automatisierung |

&nbsp;

__Entscheidung__

IaC mit Terraform wurde gewählt (4.20 vs. 2.10 Punkte). Begründung:
- **Reproduzierbarkeit & Governance** (45% Gewichtung): Essentiell für SCRUM-Iterationen und Projektbewertung.
- **Langfristige Effizienz**: Die initiale Investition (Setup-Zeit) wird durch 5 Sprints mit häufigen Änderungen kompensiert.
- **Best Practice**: Entspricht modernen Cloud-Standards und Semestermodulzielen.

Diese Evaluationsmethodik zeigt, dass Entscheidungen auf objektiven Kriterien basiert und nicht auf Bauchgefühl.

&nbsp;

---

# 5 Umsetzung

Dieser Abschnitt bietet eine strukturierte Übersicht über die technische Umsetzung der Lösung. Es beschreibt das Zusammenspiel der einzelnen Komponenten, erklärt den Deployment-Ablauf und zeigt, wie die verschiedenen Teile des Systems ineinandergreifen. Detaillierte technische Informationen zu jeder Komponente sind in den verlinkten README-Dateien der jeweiligen Verzeichnisse dokumentiert.

## 5.1 Systemarchitektur im Überblick

Die Lösung basiert auf einer **modularen Architektur** mit klar definierten Verantwortlichkeiten. Jede Komponente erfüllt eine spezifische Aufgabe und kommuniziert über definierte Schnittstellen mit den anderen Teilen des Systems. Diese Trennung ermöglicht unabhängige Entwicklung, Testing und Wartung der einzelnen Module.

```mermaid
graph TB
    subgraph "Benutzer-Ebene"
        U[👤 Endbenutzer]
        A[👨‍💼 Genehmiger]
    end
    
    subgraph "Darstellungsschicht"
        F[🖥️ Frontend<br/>Bestellformular]
    end
    
    subgraph "Prozess-Orchestrierung"
        C[Camunda Engine<br/>BPMN Prozesse]
    end
    
    subgraph "Ausführungsschicht"
        W[⚙️ Python Worker<br/>External Tasks]
        V[✅ Validierung]
    end
    
    subgraph "Cloud-Plattform"
        AZ[☁️ Azure<br/>Subscription Management]
        KV[🔐 Key Vault<br/>Secrets]
    end
    
    subgraph "Infrastruktur"
        IaC[OpenTofu/Terraform<br/>Infrastructure as Code]
    end
    
    U -->|Füllt aus| F
    F -->|REST API| C
    C -->|Prozessinstanz| V
    V -->|Valid?| C
    C -->|Approval Task| A
    A -->|Genehmigt/Abgelehnt| C
    C -->|External Task| W
    W -->|Poll Tasks| C
    W -->|Create Subscription| AZ
    W -->|Fetch Secrets| KV
    IaC -.->|Provisioniert| C
    IaC -.->|Provisioniert| W
    IaC -.->|Provisioniert| AZ
    IaC -.->|Provisioniert| KV
    
    style U fill:#e3f2fd
    style A fill:#fff3cd
    style F fill:#fffde7
    style C fill:#e3f2fd
    style W fill:#f3e5f5
    style V fill:#c8e6c9
    style AZ fill:#e1f5fe
    style KV fill:#fce4ec
    style IaC fill:#e8f5e9
```

*Die Systemarchitektur zeigt die Hauptkomponenten und deren Interaktionen.*

&nbsp;

## 5.2 Komponenten und Verantwortlichkeiten

Die folgende Übersicht zeigt die Kernkomponenten des Systems, deren technologische Basis und primäre Aufgaben. Für implementierungsspezifische Details wird auf die jeweiligen README-Dateien verwiesen.

| Komponente | Technologie | Kernaufgabe | Dokumentation |
|-----------|-------------|-------------|---------------|
| **Bootstrap** | OpenTofu + Azure AD | Einmalige Einrichtung: Service Principal, Berechtigungen, State Backend | [bootstrap/README.md](bootstrap/README.md) |
| **Infrastructure** | OpenTofu/Terraform | Automatisierte Bereitstellung aller Azure-Ressourcen (Container, Network, Storage, Security) | [infra/README.md](infra/README.md) |
| **Camunda Engine** | Docker[^13] + Camunda 7.23 | Prozess-Orchestrierung, REST-API[^6], Tasklist usw. | [docker/README.md](docker/README.md) |
| **BPMN Prozesse** | BPMN[^2] 2.0 | Geschäftslogik: Validierung[^28] → Genehmigung[^29] → Bereitstellung → Benachrichtigung | [processes/README.md](processes/README.md) |
| **Python Worker** | FastAPI[^16] + Azure SDK | Asynchrone Task-Verarbeitung, Azure-Integration, Retry-Logik, E-Mail-Versand | [app/README.md](app/README.md) |
| **Frontend** | HTML/CSS/JavaScript | Benutzeroberfläche für Bestellformular, REST-Integration mit Camunda | [frontend/README.md](frontend/README.md) |

**Architekturprinzipien:**
- **Separation of Concerns:** Klare Trennung von Orchestrierung (Camunda), Ausführung (Worker[^7]) und Darstellung (Frontend).
- **External Task Pattern:** Abtrennung zwischen Prozess-Engine und Ausführungslogik ermöglicht unabhängige Skalierung und Fehlerbehandlung.
- **Infrastructure as Code[^5]:** Vollständig automatisiertes, versioniertes und reproduzierbares Infrastruktur-Management.
- **Security by Design:** Secrets in Azure Key Vault[^8], Managed Identity[^9] für Authentifizierung, keine Credentials im Code.

&nbsp;

## 5.3 Deployment-Workflow

Das System wird über eine vollautomatisierte GitLab CI/CD-Pipeline[^12] bereitgestellt. Der Deployment-Prozess folgt einer definierten Abfolge von Stages, die sicherstellt, dass Infrastruktur, Anwendungskomponenten und Prozessdefinitionen in der korrekten Reihenfolge deployed werden.

**Deployment-Reihenfolge:**

1. **Infrastruktur-Provisionierung:** OpenTofu erstellt alle benötigten Azure-Ressourcen (Container Registry, Container Instances, Key Vault usw.).

2. **Container-Build:** Docker-Images für Camunda und Worker werden gebaut und in die Azure Container Registry gepusht.

3. **BPMN-Deployment:** Prozessdefinitionen werden in die laufende Camunda-Instanz deployed.

4. **Worker-Start:** Python-Worker-Container wird gestartet und beginnt mit dem Polling von External Tasks.

5. **Health-Check:** Automatische Überprüfung der Systemverfügbarkeit und Konnektivität.

Die Pipeline wurde bewusst für manuelles Triggering konfiguriert und wird nicht automatisch bei Push auf den `main`-Branch ausgelöst. Durch die GitLab[^26]-Variable `TRIGGER_PIPELINE` kann die Pipeline gezielt über die GitLab-UI gestartet werden, wodurch eine kontrollierte Deployment-Steuerung ermöglicht und unnötige vollständige Pipeline-Durchläufe vermieden werden.

**Wichtige Pipeline-Stages:**

| Stage | Zweck | Ergebnis |
|-------|-------|----------|
| `validate-plan` | Terraform-Code validieren, Änderungen simulieren. | Plan-Output für Review |
| `apply` | Infrastruktur provisionieren/aktualisieren. | Live-Infrastruktur in Azure |
| `build-container` | Container-Images bauen und registrieren | Images in ACR verfügbar. |
| `deploy-bpmn` | Prozesse in Camunda deployen. | Prozess startbereit |
| `deploy-function` | Worker-Container starten. | Worker pollt Tasks |
| `health-check` | System-Readiness überprüfen. | Statusbericht |

Für detaillierte Konfiguration, Umgebungsvariablen und Fehlerbehandlung siehe [.gitlab-ci.yml](.gitlab-ci.yml).

&nbsp;

## 5.4 Datenfluss im Bestellprozess

Der folgende Ablauf beschreibt stichwortartig, wie eine Bestellung vom Benutzer durch das System fliesst:

1. **Benutzer** füllt das Frontend-Formular aus und sendet die Bestellung ab.
2. **Frontend** ruft die Camunda REST-API auf und startet eine Prozessinstanz.
3. **Camunda** führt die serverseitige **Validierung** der Eingabedaten durch.
4. Bei gültigen Daten wird ein **Approval-Task** erstellt und dem Genehmiger zugewiesen.
5. **Genehmiger** prüft die Anfrage und genehmigt oder lehnt sie über die Tasklist ab.
6. Bei Genehmigung erstellt Camunda einen **External Task** mit dem Topic `create-azure-subscription`.
7. **Python Worker** pollt kontinuierlich (alle 5 Sekunden) nach neuen External Tasks.
8. Worker verarbeitet den Task: Ruft Azure Management API auf, erstellt Subscription, setzt Tags.
9. Worker meldet Erfolg/Fehler an Camunda zurück und **versendet Bestätigungs-E-Mail**
10. Prozessinstanz wird abgeschlossen und archiviert.

Dieser Ablauf nutzt das **External Task Pattern**, das eine robuste, fehlertolerante Verarbeitung mit automatischen Retries und Exponential Backoff[^30] ermöglicht. Technische Details zur Implementierung sind in [app/README.md](app/README.md) und [processes/README.md](processes/README.md) dokumentiert.

&nbsp;

---

# 6 Testverfahren

Dieses Kapitel beschreibt das Testkonzept für den Proof of Concept. Die Tests belegen, dass der End-to-End-Prozess (Frontend → Camunda → Worker/SMTP → Azure) technisch funktioniert, Fehlerzustände korrekt behandelt werden und die Infrastruktur reproduzierbar bereitgestellt werden kann. Alle Tests laufen in der Stage-Umgebung mit aktiviertem `SIMULATION_MODE`, um Kosten und Seiteneffekte zu vermeiden.

**ℹ️ Hinweis:** In GitLab kann es vorkommen, dass GIFs nicht korrekt angezeigt werden oder pausiert wirken. Bitte die Seite neu laden oder alternativ einen anderen Browser verwenden.

&nbsp;

```mermaid
flowchart TD
    A[Definition der Testfälle] --> B[Vorbereitung Testdaten + Umgebung]
    B --> C[Ausführung der Testfälle]
    C --> D{Test erfolgreich?}
    D -->|Ja| E[Dokumentation + Evidenz]
    D -->|Nein| F[Fehleranalyse + Dokumentation]
```

&nbsp;

## 6.1 Testfälle

| Testfall 1 | Erfolgreiches Absenden des Bestellformulars |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Camunda Container läuft<br>- External Task Worker läuft<br>- Frontend unter `/frontend` erreichbar |
| Erwartetes Ergebnis    | Formular wird erfolgreich abgeschickt, Success-Banner wird angezeigt, neuer Task erscheint in Camunda Tasklist. |
| Testablauf             | 1. Frontend im Browser öffnen<br>2. Testdaten eingeben: Name, Email, Kostenstelle, Projektname usw.<br>3. Eine Umgebung wählen (z. B. dev)<br>4. Formular absenden<br>5. Prüfen: Grüner Success-Banner erscheint<br>6. In Camunda Tasklist neuer Task mit korrektem Subscription-Namen prüfen |
| Effektives Ergebnis    | Success-Banner erscheint, Task mit korrektem Subscription-Namen in Camunda Tasklist erstellt. |
| Screenshot / Logfiles | ![Testcase1](img/Testcase1.gif)<br>*Absenden des Bestellformulars*  |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 2 | Client-side Validation der Pflichtfelder |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Frontend verfügbar |
| Erwartetes Ergebnis    | Formular kann nicht abgeschickt werden, wenn Name-Feld leer ist. Fehler wird angezeigt. |
| Testablauf             | 1. Frontend öffnen<br>2. Name-Feld leer lassen, Rest ausfüllen<br>3. Absenden → Fehler: "Name erforderlich"<br>4. Submit-Button bleibt deaktiviert |
| Effektives Ergebnis    | Submit blockiert, Meldung "Name erforderlich" wird angezeigt. Kein Request gesendet. |
| Screenshot / Logfiles | ![Testcase2](img/Testcase2.gif)<br>*Absenden ohne Name* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 3 | CSRF[^11]-Schutz für Camunda REST API |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Camunda REST API aktiv<br>- CORS & CSRF konfiguriert |
| Erwartetes Ergebnis    | POST ohne CSRF-Token wird abgelehnt (403 Forbidden); mit Token funktioniert Prozessstart (200 OK). |
| Testablauf             | 1. POST ohne Token<br>2. Token holen <br>3. Cookies prüfen<br>4. POST mit Token erneut versuchen |
| Effektives Ergebnis    | POST ohne Token gab **200 OK** zurück (nicht 403), keine XSRF-TOKEN Cookies in Response, CSRF-Schutz nicht aktiv. |
| Screenshot / Logfiles | ![Testcase3](img/Testcase3.gif)<br>*Negativtest: Post ohne Token* |
| Problemstellungen      | CSRF-Schutz ist in Camunda-Konfiguration nicht aktiv. Security-Risiko: REST API akzeptiert POST/PUT/DELETE ohne Token-Validierung. |
| Testergebnis           | ❌ Fehlgeschlagen |

&nbsp;

| Testfall 4 | External Task Verarbeitung nach Approval |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Worker läuft<br>- Camunda erreichbar<br>- Approval-Task ist ausstehend |
| Erwartetes Ergebnis    | Nach Genehmigung durch Cloud-Team wird External Task `create-azure-subscription` angelegt und von Worker verarbeitet. |
| Testablauf             | 1. Formular absenden → Prozess startet<br>2. Email-Task wird automatisch abgeschlossen<br>3. Approval-Task manuell auf approved setzen<br>4. Worker pollt und verarbeitet `create-azure-subscription` Task<br>5. Task wird abgeschlossen |
| Effektives Ergebnis    | Approval erzeugte External Task `create-azure-subscription`, Worker holte ihn ab und schloss ihn ab. |
| Screenshot / Logfiles | ![Testcase4](img/Testcase4.gif)<br>*External Task Verarbeitung* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 5 | Retry-Mechanismus bei Worker-Fehler |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Worker läuft<br>- Camunda läuft<br>- Approval-Task ist vorbereitet |
| Erwartetes Ergebnis    | 1. Prozess wird bis zum `create-azure-subscription` Task durchgeführt<br>2. Worker wird gestoppt<br>3. Task bleibt in Camunda offen<br>4. Worker wird neu gestartet<br>5. Nach ~5-10 Sekunden pollt Worker den Task erneut und verarbeitet ihn erfolgreich |
| Testablauf             | 1. Formular ausfüllen, absenden<br>2. Approval genehmigen → `create-azure-subscription` Task wird angelegt<br>3. Beobachten: Task erscheint im Cockpit als offen<br>4. Worker-Container stoppen<br>5. In Cockpit: Task bleibt offen, Status wird nicht aktualisiert<br>6. Worker-Container starten<br>7. Nach kurzer Zeit: Worker pollt erneut, Task wird verarbeitet und completed |
| Effektives Ergebnis    | Task blieb während Worker-Stop offen, nach Neustart wurde er erneut gepollt und erfolgreich abgeschlossen. |
| Screenshot / Logfiles | ![Testcas5](img/Testcase5.gif)<br>*Stop Worker Container* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 6 | E-Mail-Versand nach Subscription-Erstellung |  
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - SMTP konfiguriert und erreichbar<br>- Key Vault Zugriff aktiv<br>- Test-Mailbox verfügbar |
| Erwartetes Ergebnis    | Nach erfolgreichem Worker-Task wird automatisch eine Confirmation-Email an `responsibleEmail` versendet. E-Mail enthält Subscription-ID und Subscription name. |
| Testablauf             | 1. Formular mit Emailadresse absenden<br>2. Approval-Task genehmigen<br>3. Mailbox prüfen: Email mit Betreff "Subscription Confirmation"<br>4. Email-Inhalt prüfen: Subscription-ID (z.B. "sub-contoso-dev-testapp-12345") enthalten |
| Effektives Ergebnis    | Confirmation-Mail mit Subscription-ID zugestellt. |
| Screenshot / Logfiles | ![Testcase6](img/Testcase6.gif)<br>*Confirmation E-Mail* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 7 | Ablehnung der Bestellung (kein Subscription-Create) |  
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Frontend und Camunda erreichbar<br>- Worker läuft<br>- Approval-Task steht zur Entscheidung an |
| Erwartetes Ergebnis    | Wird die Bestellung abgelehnt, darf **keine** Subscription angelegt und kein `create-azure-subscription` External Task ausgeführt werden. |
| Testablauf             | 1. Formular absenden<br>2. Approval-Task im Camunda Cockpit auf **rejected** setzen<br>3. Camunda-Prozessverlauf prüfen: keine Weiterleitung in den Subscription-Create-Task |
| Effektives Ergebnis    | Prozess endet nach Ablehnung ohne Subscription-Erstellung. Kein `create-azure-subscription` Task wurde ausgelöst. Keine E-Mail versendet (nicht implementiert). |
| Screenshot / Logfiles | ![Testcase7](img/Testcase7.gif)<br>*Subscription Order rejected* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 8 | Multi-Environment Bestellungen |  
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Frontend verfügbar<br>- Camunda läuft |
| Erwartetes Ergebnis    | Für jede ausgewählte Umgebung wird eine **separate** Prozessinstanz mit korrektem Subscription-Namen gestartet. Beispiel: "dev" + "prod" gewählt = 2 Instanzen: "sub-contoso-dev-myapp" und "sub-contoso-prod-myapp". |
| Testablauf             | 1. Formular ausfüllen<br>2. Umgebungen auswählen: **dev** ✓, **test** ✓, **prod** (nicht angehakt)<br>3. Absenden<br>4. Success-Banner: sollte 2 Prozess-IDs zeigen (eine für dev, eine für test)<br>5. In Camunda Cockpit prüfen: 2 neue Instanzen mit "dev" und "test" im Namen  |
| Effektives Ergebnis    | Zwei Instanzen angelegt: sub-it-dev-testcase8 und sub-it-test-testcase8. |
| Screenshot / Logfiles | ![Testcase8](img/Testcase8.gif)<br>*Multi-Environment Test* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 9 | E-Mail-Versand bei erfolgreichem Formularabsenden |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Worker läuft<br>- SMTP konfiguriert<br>- External Task Worker für `send-order-received-email` aktiv<br>- Test-Email verfügbar |
| Erwartetes Ergebnis    | Sofort nach Formular-Absendung wird automatisch eine "Order Received" Eingangsbestätigung-E-Mail versendet (vor Genehmigung!). Mail kommt innerhalb ~5-10 Sekunden an. |
| Testablauf             | 1. Formular mit Emailadresse ausfüllen<br>2. Absenden → Success-Banner erscheint<br>3. Mailbox öffnen: Email mit dem Inhalt "Bestellung eingegangen" sollte vorhanden sein<br>4. Zeitstempel prüfen: Email kam innerhalb 5-10 Sekunden nach Absendung an |
| Effektives Ergebnis    | Eingangsbestätigung traf nach ca. 6 Sekunden ein. |
| Screenshot / Logfiles | ![Testcase9](img/Testcase9.gif)<br>*Received E-Mail* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

| Testfall 10 | End-to-End Prozess (komplett durchlaufen) |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Voraussetzungen        | - Alle Komponenten laufen (Frontend, Camunda, Worker)<br>- User hat Approval-Rechte |
| Erwartetes Ergebnis    | Prozess wird von Start bis Completion durchlaufen: Formular → Prozessstart → Email-Task → Approval → Subscription-Worker → Completion. |
| Testablauf             | 1. Formular ausfüllen und absenden<br>2. Prüfen ob received Email erhalten<br>3. Approval-Task genehmigen<br>4. Subscription-Worker Task verarbeitet<br>5. Prüfen ob confirmation Email erhalten<br>6. Prozess abgeschlossen |
| Effektives Ergebnis    | End-to-End-Durchlauf erfolgreich: Formular → Email-Task → Approval → Subscription-Worker → Prozess abgeschlossen. |
| Screenshot / Logfiles | ![Testcase10](img/Testcase10.gif)<br>*Bestellprozess Durchlauf komplett* |
| Problemstellungen      | - |
| Testergebnis           | ✅ Erfolgreich |

&nbsp;

## 6.2 Testresultat 

**Testabschlussrate**: 9 von 10 Testfällen erfolgreich (90% Erfolgsquote)

Die durchgeführten Tests belegen, dass der End-to-End-Prozess technisch zuverlässig funktioniert. Der Bestellprozess von der Formularabsendung über die Genehmigung bis zur Subscription-Erstellung arbeitet stabil. Das External Task Pattern mit asynchroner Worker-Verarbeitung und Retry-Mechanismen hat sich bewährt. Multi-Environment-Bestellungen, Email-Versand und Fehlerbehandlung funktionieren wie erwartet.

&nbsp;

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'pie1': '#90EE90', 'pie2': '#FFB6C6'}}}%%
pie title Testabschlussrate (10 Testfälle)
    "Erfolgreich (9)" : 90
    "Fehlgeschlagen (1)" : 10
```

__Erfolgreiche Testfälle:__

| # | Testfall | Beschreibung |
|---|----------|-------------|
| 1 | Formularabsenden | Frontend-Integration und Prozessstart funktionieren. |
| 2 | Client-Validierung | Pflichtfelder werden korrekt validiert |
| 4 | External Task | Worker verarbeitet Tasks nach Approval korrekt. |
| 5 | Retry-Mechanismus | Fehlerbehandlung und Recovery arbeiten zuverlässig. |
| 6 | E-Mail-Versand | Bestätigungsmails werden versendet. |
| 7 | Ablehnung | Prozess endet korrekt ohne Subscription-Erstellung. |
| 8 | Multi-Environment | Mehrere Umgebungen pro Bestellung funktionieren. |
| 9 | Eingangsbestätigung | "Order Received"-Email wird sofort versendet. |
| 10 | End-to-End | Kompletter Prozessdurchlauf erfolgreich. |

__Kritischer Befund: CSRF-Schutz (Testfall 3)__
**Sicherheitslücke entdeckt:** Die Camunda REST-API validiert CSRF-Tokens nicht korrekt. POST/PUT/DELETE-Requests werden ohne Token akzeptiert (HTTP 200 statt 403). Dies ermöglicht theoretisch Cross-Site Request Forgery Attacken.

__Fazit:__
Das System ist funktionsfähig und stabil. Die Architektur (Separation of Concerns, External Task Pattern, IaC) bewährt sich in der Praxis. Nach Behebung der CSRF-Sicherheitslücke sowie der Einrichtung einer HTTPS-Verbindung mit Zugriff ausschliesslich über ein Application Gateway[^17] mit entsprechender WAF[^18] ist das System soweit produktionsreif für den betrieblichen Einsatz.

&nbsp;

---

# 7 Projektabschluss

## 7.1 Abschliessende Risikobilanz

Die Risikoanalyse hat während des Projektverlaufs eine wertvolle Kontrollfunktion erfüllt. Alle fünf identifizierten Risiken wurden systematisch überwacht und durch gezielte Massnahmen mitigiert. Am Projektende präsentiert sich die Risikolage als deutlich entschärft:

| Risiko | Final-Score | Status | Reduktion | Mitigation |
|--------|-------------|--------|-----------|-----------|
| R1: Fehlerhafte Modellierung | 1 🟢 | Niedrig | 4 → 1 (−75%) | BPMN-Validierung, Tests, Peer-Review |
| R2: Authentifizierung Azure | 4 🟢 | Mittel | 10 → 4 (−60%) | Service Principal + Managed Identity |
| R3: Unsichere Secrets | 4 🟢 | Niedrig | 10 → 4 (−60%) | Azure Key Vault + Managed Identity |
| R4: Unerwartete Kosten | 5 🟡 | Mittel | 6 → 5 (−17%) | Governance-Tags, Budget-Alerts |
| R5: Zeitverzug | 2 🟢 | Niedrig | 9 → 2 (−78%) | Realistische Planung, Pufferzeiten |

**Ergebnis:** 4 Risiken auf **Niedrig** (🟢), 1 Risiken auf **Mittel** (🟡), **keine kritischen Risiken**. Die durchschnittliche Risiko-Score-Reduktion beträgt **60%** über alle Risiken. Das Projekt endet damit in einer kontrollierten Risikolage, in der alle identifizierten Gefahren durch konkrete Massnahmen adressiert und auf tolerierbare Niveaus reduziert wurden.

## 7.2 Technisches Fazit

Die technische Umsetzung des Projekts hat gezeigt, dass die gewählte Architektur und der Technologie-Stack für den Einsatz in einer produktiven Umgebung grundsätzlich geeignet sind. Die Entkopplung von Prozessorchestrierung (Camunda) und Ausführungslogik (Standalone‑Worker) durch das External‑Task‑Pattern hat sich als robuste und zukunftsfähige Lösung erwiesen. Dieses Pattern ermöglicht eine fehlertolerante Verarbeitung mit automatischen Retries, Exponential Backoff und klarer Fehlerbehandlung. Die asynchrone Verarbeitung durch den Python Worker erlaubt zudem eine unabhängige Skalierung und Wartung der einzelnen Komponenten, ohne dass die Prozess-Engine beeinträchtigt wird. 

Die vollständige Automatisierung der Infrastruktur mit OpenTofu (Terraform) hat sich auch wenn es lange gebraucht hat zu entwicklen, als äusserst Gewinnbringend herausgestellt. Die modulare Strukturierung in Bootstrap, Infrastruktur und Anwendungskomponenten ermöglicht eine klare Trennung der Verantwortlichkeiten und erhöht die Nachvollziehbarkeit erheblich. In kombination mit dem zentralen State-Management[^31] über den Azure Blob Storage werden Konflikte verhindert und eine konsistente Verwaltung des Infrastrukturstatus sichergestellt. Diese Kombination aus Infrastructure as Code und versionskontrolliertem Deployment bildet das Rückgrat der gesamten Lösung.

Im Bereich Security und Secret-Management hat sich die Kombination aus Managed Identities, Azure Key Vault und GitLab Secrets als sicheres Konzept bewährt. Durch den konsequenten Verzicht auf hartcodierte Credentials im Quellcode und die zentrale Verwaltung sämtlicher Secrets in Azure Key Vault wurde das Sicherheitsrisiko minimiert. Die Authentifizierung über Managed Identity eliminierte die Notwendigkeit manueller Secret-Rotation und reduziert die Angriffsfläche erheblich.

Die vollautomatisierte GitLab CI/CD-Pipeline stellt sicher, dass Infrastruktur, Container-Images und BPMN-Prozesse konsistent und nachvollziehbar bereitgestellt werden. Die definierten Stages garantieren eine strukturierte Deployment-Reihenfolge und ermöglichen frühzeitige Fehlererkennnung. Der SIMULATION_MODE erwies sich dabei als besonders wertvoll für schnelle, kosteneffiziente End-to-End-Tests[^33], ohne dass echte Azure-Ressourcen provisioniert werden mussten.

Während der Umsetzung haben sich einige technische Herausforderungen ergeben, die wertvolle Erkenntnisse lieferten. Die CORS[^10]- und CSRF-Konfiguration zwischen Frontend und Camunda erforderte eine präzise Abstimmung, was zu einem tieferen Verständnis der Security-Mechanismen führte. Die Umstellung von Docker Hub auf Azure Container Registry[^14] aufgrund von Rate Limits zeigte die Wichtigkeit der frühzeitigen Identifikation externer Abhängigkeiten. Die Balance zwischen Pipeline-Sicherheit und Development-Geschwindigkeit, also zwischen lokalem Testen und zentraler Pipeline-Ausführung, ist ein bewusster Trade-off, der dokumentiert und akzeptiert wurde.

Die modulare Architektur mit klaren Schnittstellen ermöglicht eine flexible Erweiterung des Systems. Neue External Task Topics können problemlos hinzugefügt werden, zusätzliche Genehmigungsschritte lassen sich im BPMN-Modell integrieren, und die Infrastruktur kann durch Anpassung der Terraform-Module erweitert werden. Insgesamt demonstriert das Projekt erfolgreich, dass eine vollständig automatisierte, cloud-native Lösung für die Bereitstellung von Azure Subscriptions technisch umsetzbar ist. Die gewählte Architektur bietet eine solide Grundlage für den produktiven Einsatz und zukünftige Erweiterungen.

## 7.3 Persönliches Fazit

Dieses Projekt war für mich technisch eine der grössten Herausforderungen, denen ich mich bisher gestellt habe. Es war das erste Mal, dass ich mich mit Frontend-Entwicklung, Prozessmodellierung mit BPMN und der Arbeit mit REST-APIs auseinandersetzte. Jeder dieser Bereiche brachte seine eigenen Komplexitäten mit sich, und die Kombination aller drei Aspekte in einem einzigen Projekt stellte mich wiederholt vor scheinbar unüberwindbare Hürden. Es gab Momente, in denen ich das Gefühl hatte, nicht mehr weiterzukommen und festzustecken. Doch gerade in diesen Situationen habe ich gelernt, wie wichtig es ist, nicht aufzugeben und bewusst einen oder zwei Schritte zurückzugehen, bevor man wieder einen nach vorne macht.

Die iterative Vorgehensweise nach SCRUM hat mir dabei enorm geholfen. Sie zwang mich dazu, Risiken früh zu erkennen, mich auf ein funktionsfähiges MVP zu konzentrieren und nicht in Perfektionismus zu verfallen. Wenn ich merkte, dass ein technischer Ansatz in eine Sackgasse führte, habe ich gelernt, zurückzutreten, die Situation neu zu bewerten und einen alternativen Weg zu suchen. Diese Fähigkeit, flexibel zu bleiben und Rückschritte als Teil des Lernprozesses zu akzeptieren, hat mich persönlich stark weiterentwickelt.

Besonders herausfordernd war die Arbeit mit dem Frontend und der Integration über REST-APIs. Als jemand, der sich bisher hauptsächlich auf Backend-Technologien konzentriert hat, war es zunächst frustrierend, mit HTML, CSS, JavaScript und der Browser-Kommunikation zu kämpfen. Themen wie CORS, CSRF-Token und asynchrone Requests waren für mich völlig neu. Ähnlich verhielt es sich mit der BPMN-Prozessmodellierung, die Logik eines Geschäftsprozesses in einem grafischen Modell abzubilden und dieses dann technisch mit Camunda umzusetzen, erforderte ein komplett neues Denkmuster. Doch gerade diese Herausforderungen haben mir gezeigt, wie wichtig es ist, aus der eigenen Komfortzone herauszutreten.

Rückblickend bin ich extrem dankbar, dass ich mich für dieses Projekt entschieden habe. Ich konnte unglaublich viel lernen, nicht nur technisch, sondern auch in Bezug auf Problemlösungskompetenz, Durchhaltevermögen und strukturiertes Arbeiten. Die Erkenntnis, dass klare Schnittstellen zwischen Frontend, Backend und Prozess-Engine sowie ein schlankes, verständliches BPMN-Modell entscheidend für Wartbarkeit und Erweiterbarkeit sind, werde ich in zukünftigen Projekten definitiv mitnehmen. Auch wenn es zeitweise sehr anstrengend war und ich oft an meine Grenzen gestossen bin, hat sich der Aufwand gelohnt. Dieses Projekt hat mich nicht nur fachlich, sondern auch persönlich ein grosses Stück vorangebracht.

## 7.4 Mögliche Weiterentwicklung

Für eine produktive Bereitstellung stehen vor allem die Security und Betriebsstabilität im Vordergrund. Das Frontend sollte über strikte CSP-Header nur vertrauenswürdige JavaScript-Quellen zulassen, E-Mail-Adressen serverseitig validieren und Rate-Limiting gegen übermässige Requests pro Benutzer erzwingen. Jeglicher Traffic soll ausserdem ausschliesslich über HTTPS geführt werden. Zudem sollte für den produktiven Einsatz die Verbindung via Application Gateway mit entsprechender WAF abgesichert werden. Die aktuelle Konfiguration nutzt öffentliche IPs für den Container, das erhöht die Angriffsfläche (keine vorgelagerte WAF, keine Private Endpoints, schwierigeres IP-Restricting) und ist daher für Produktion nicht empfehlenswert. Für den Webzugriff bietet sich eine Azure Static Web App mit erzwungenem HTTPS an, während die Camunda-Instanz durch einen aktiven CSRF-Filter abgesichert werden sollte. Zugriff auf das Frontend kann zusätzlich über Entra ID[^19] Gruppen eingeschränkt werden, sodass z. B. nur IT-Verantwortliche des jeweiligen Instituts Subscriptions bestellen dürfen. Auf Datenbankseite sind in Produktion mehrere Verfügbarkeitszonen vorzusehen. UX-seitig lohnen sich Formularoptimierungen mit der Möglichkeit, die Sprache zu wechseln (Englisch/Deutsch) sowie erweiterte Genehmigungswege (z. B. Institutsleitung, Kostenstellenverantwortliche usw.), um Governance-Anforderungen besser abzudecken. Ergänzend sollte eine Benachrichtigung für abgelehnte Bestellungen implementiert werden, damit Antragstellende auch im Rejection-Fall per E-Mail informiert werden.

# 8 Schlusswort

Diese Semesterarbeit war eine Reise voller neuer Erfahrungen, Herausforderungen und Lernmomente. Vom ersten Gedanken, einen automatisierten Bestellprozess für Azure Subscriptions zu entwickeln, bis zur finalen Umsetzung und Dokumentation. Jeder Schritt hat mich als Entwickler und Person weitergebracht. Das Projekt hat mir nicht nur Einblick in modernste Cloud-Technologien gegeben, sondern mich auch gelehrt, mit Frustration umzugehen und in schwierigen Momenten beharrlich zu bleiben.

Ich möchte an dieser Stelle zwei Menschen danken, die mich während dieser Arbeit massgeblich unterstützt haben. Zunächst danke ich **Projektleiter** für seine Unterstützung im Projektmanagement und seine Offenheit, verschiedene Ansätze und Probleme mit mir zu diskutieren. Seine konstruktiven Rückmeldungen und die Bereitschaft, meine Ideen zu hinterfragen und gemeinsam bessere Lösungen zu finden, waren wertvoll für den Erfolg dieses Projekts. Gleichermassen danke ich **Fachdozent** für seine Geduld beim Beantworten meiner Fragen und für die praktischen Beispiele, die er mir gezeigt hat, insbesondere beim Thema E-Mail-Versand, wo sein Wissen mir geholfen hat, die Lösung elegant und zuverlässig umzusetzen. Seine fachliche Kompetenz und die Bereitschaft, sich Zeit für Erklärungen zu nehmen, haben mir vieles vereinfacht.

Diese Arbeit ist mehr als nur ein technisches Projekt. Sie ist ein Beweis dafür, dass man auch als unerfahrener Entwickler komplexe Aufgaben bewältigen kann, wenn man bereit ist zu lernen, Rückschläge zu akzeptieren und nicht aufzugeben. Ich freue mich auf zukünftige Projekte, in denen ich die in dieser Arbeit erworbenen Fähigkeiten und Erkenntnisse weiterentwickeln und vertiefen kann.

## 8.1 Quellenverzeichnis

* Microsoft Copilot (2025, Oktober 31). *Prompt: Create a image of the order process for Azure subscriptions.* Microsoft Copilot: https://copilot.microsoft.com/
* ChatGPT (2025, November 06). *Antwort von ChatGPT auf die Frage: Wir wird das Risiko-Level Berechnet?* ChatGPT: https://chatgpt.com
* Miro Board Template (2025, November 07). *Mad Sad Glad Retrospektive* Miro: https://miro.com/de/templates/mad-sad-glad-retrospective/
* Microsoft Learn (2025, Dezember 05). *End-to-end governance in Azure when using CI/CD*. https://learn.microsoft.com/en-us/devops/operate/governance-cicd
* Microsoft Learn (2025, Dezember 12). *Terraform Service Principal Authentication*. https://learn.microsoft.com/en-us/azure/developer/terraform/authenticate-to-azure
* Microsoft Learn (2025, Dezember 12). *Azure RBAC Best Practices*. https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices
* Figma (2025, Dezember 15). *Azure Subscription Order Portal (UI Design)*. https://www.figma.com/make/qBXbr2Uz0nmhWWTgEZt1Ts/Azure-Subscription-Order-Portal?node-id=0-1&p=f&t=aRLXdBiggQmeQVb3-0
* ChatGPT (2025, Dezember 28). *CORS-Web-Fragment-Konfiguration für Tomcat/Camunda*. ChatGPT: https://chatgpt.com
* ChatGPT (2025, Dezember 28). *Startup-Script für automatisiertes BPMN-Deployment*. ChatGPT: https://chatgpt.com
* Camunda (2025, Dezember 30). *Camunda 7.23 Documentation - External Tasks and Worker Pattern*. Camunda Official Documentation: https://docs.camunda.org/manual/7.23/user-guide/process-engine/external-tasks/
* Microsoft Learn (2025, Dezember 30). *Azure Container Registry Documentation - Container Management and Best Practices*. https://learn.microsoft.com/en-us/azure/container-registry/
* Microsoft Learn (2025, Dezember 30). *Azure Key Vault - Secure Secret Management*. https://learn.microsoft.com/en-us/azure/key-vault/
* FastAPI Developers (2025, Januar 15). *FastAPI - Modern Python Web Framework for Building REST APIs*. FastAPI Official Documentation: https://fastapi.tiangolo.com/
* OpenTofu Contributors (2025, Januar 15). *OpenTofu - Open-Source Infrastructure as Code Tool*. OpenTofu Official Documentation: https://opentofu.org/
* GitLab (2025, Januar 15). *GitLab CI/CD - Continuous Integration and Deployment Documentation*. GitLab Official Documentation: https://docs.gitlab.com/ee/ci/
* Docker (2025, Januar 15). *Docker Documentation - Container Platform and Container Runtime*. Docker Official Documentation: https://docs.docker.com/
* Microsoft Learn (2025, Januar 15). *Azure CLI Documentation - Command-Line Interface for Azure Resource Management*. https://learn.microsoft.com/en-us/cli/azure/
* Python Software Foundation (2025, Januar 15). *Azure SDK for Python - Python Library for Azure Services*. https://learn.microsoft.com/en-us/python/api/

## 8.2 Glossar

[^1]: __Azure Subscription__ ist ein Abrechnungs- und Verwaltungscontainer in Azure. Sie enthält Ressourcen und definiert Grenzen für Kosten, RBAC und Governance.

[^2]: __BPMN (Business Process Model and Notation)__ ist ein Standard-Format zur grafischen Modellierung von Geschäftsprozessen. Es ermöglicht eine präzise Beschreibung von Prozessabläufen.

[^3]: __External Task Pattern__ ist ein Architekturmuster in Camunda, bei dem die Prozess-Engine (Camunda) und die Ausführungslogik (Worker) entkoppelt sind. Der Worker pollt asynchron nach Aufgaben.

[^4]: __Terraform / OpenTofu__ ist ein Infrastructure as Code Tool zur automatisierten Bereitstellung und Verwaltung von Cloud-Infrastruktur. Code wird versioniert und reproduzierbar deployed.

[^5]: __Infrastructure as Code (IaC)__ ist ein Konzept, bei dem Infrastruktur vollständig mit Code definiert, versioniert und automatisiert bereitgestellt wird.

[^6]: __REST API (Representational State Transfer)__ ist eine webbasierte Schnittstelle, über die Systeme Daten austauschen können. Sie nutzt Standard-HTTP-Methoden (GET, POST, PUT, DELETE).

[^7]: __Python Worker__ ist eine eigenständige Anwendung, die External Tasks von Camunda verarbeitet. Sie führt geschäftslogische Operationen wie Azure-Subscriptions-Erstellung oder Email-Versand durch.

[^8]: __Azure Key Vault__ ist ein Dienst zur sicheren Verwaltung von Secrets (Passwörter, API-Keys, Zertifikate). Er verhindert, dass Secrets im Code hardcodiert werden.

[^9]: __Managed Identity__ ist ein sicherer Authentifizierungsmechanismus in Azure, bei dem eine Anwendung ohne Passwort auf andere Azure-Ressourcen zugreift. Azure verwaltet die Credentials automatisch.

[^10]: __CORS (Cross-Origin Resource Sharing)__ ist ein Sicherheitsmechanismus, der definiert, welche Webseiten JavaScript-Requests gegen ein Server-API machen dürfen.

[^11]: __CSRF (Cross-Site Request Forgery)__ ist ein Sicherheitsangriff, bei dem ein Angreifer dem Benutzer eine manipulierte Anfrage unterjubelt. CSRF-Token schützen davor.

[^12]: __GitLab CI/CD Pipeline__ ist ein automatisierter Workflow in GitLab, der bei Code-Changes automatisch Tests ausführt und Deployments durchführt.

[^13]: __Docker__ ist eine Container-Plattform, die Anwendungen mit allen Abhängigkeiten in isolierten Containern verpackt. Dies ermöglicht konsistente Ausführung in verschiedenen Umgebungen.

[^14]: __Azure Container Registry (ACR)__ ist ein privates Docker-Registrierungszentrum in Azure. Es speichert Container-Images und verwaltet deren Versionen.

[^15]: __SMTP (Simple Mail Transfer Protocol)__ ist ein Protokoll zum Versand von E-Mails. Es wird vom Python Worker genutzt, um Benachrichtigungen zu versenden.

[^16]: __FastAPI__ ist ein modernes Python-Framework zur Erstellung von REST-APIs. Es ist performant, typsicher und einfach zu verwenden.

[^17]: __Application Gateway__ ist ein Load Balancer und Reverse Proxy in Azure. Er verteilt Anfragen auf Backend-Systeme und kann WAF-Schutz bieten.

[^18]: __WAF (Web Application Firewall)__ ist ein Sicherheitsmechanismus, der HTTP-Requests analysiert und schädliche Anfragen blockiert (SQL Injection, XSS, DDoS etc.).

[^19]: __Entra ID__ ist das Identity and Access Management System von Microsoft. Es verwaltet Benutzer, Gruppen und Zugriff auf Ressourcen.

[^20]: __SCRUM__ ist eine agile Projektmanagement-Methode, bei der Arbeit in kurzen, iterativen Zyklen (Sprints) von typischerweise 1-4 Wochen durchgeführt wird.

[^21]: __Sprint__ ist ein festes Zeitfenster im SCRUM (z.B. 2 Wochen), in dem ein Team an einem definierten Satz von User Stories arbeitet.

[^22]: __User Story__ ist eine Anforderung, die aus Sicht eines Nutzers formuliert wird (z.B. "Als Mitarbeiter möchte ich eine Subscription bestellen...").

[^23]: __Definition of Done (DoD)__ sind festgelegte Kriterien, wann eine User Story als vollständig erledigt gilt (Tests geschrieben, Code-Review, dokumentiert etc.).

[^24]: __Definition of Ready (DoR)__ sind Voraussetzungen, die erfüllt sein müssen, bevor eine User Story bearbeitet werden kann (Anforderung klar, akzeptanzkriterien definiert etc.).

[^25]: __Jira__ ist ein weit verbreitetes Projektmanagement-Tool, das zur Planung, Verfolgung und Visualisierung von Aufgaben und Sprints verwendet wird.

[^26]: __Git / GitLab__ sind ein Versionskontrollsystem (Git) und eine Plattform (GitLab) zur Verwaltung von Quellcode, Zusammenarbeit und Nachverfolgung von Änderungen.

[^27]: __SIMULATION_MODE__ ist ein Betriebsmodus, bei dem der Worker keine echten Azure-Ressourcen erstellt, sondern Mock-Daten generiert. Dies ermöglicht kostenlose Tests.

[^28]: __Validation__ ist die Überprüfung von Eingabedaten (z.B. Formularfelder) auf Gültigkeit und Vollständigkeit, bevor der Prozess fortgesetzt wird.

[^29]: __Approval__ ist ein Genehmigungsschritt im Prozess, bei dem eine berechtigte Person die Anfrage prüft und genehmigt oder ablehnt.

[^30]: __Exponential Backoff__ ist eine Retry-Strategie, bei der der zeitliche Abstand zwischen Wiederholungen mit jedem Versuch exponentiell erhöht wird (z.B. 1s, 2s, 4s, 8s).

[^31]: __State-Management__ ist die zentrale Verwaltung des Infrastruktur-Status, typischerweise in einer Datei (Terraform State), um Konflikte und Inkonsistenzen zu vermeiden.

[^32]: __Modularisierung__ beschreibt die Strukturierung des Codes und der Infrastruktur in eigenständige, wiederverwendbare Module mit klaren Verantwortlichkeiten.

[^33]: __End-to-End Test__ ist ein Test, der den kompletten Prozessdurchlauf von Anfang bis Ende durchläuft (Frontend → Camunda → Worker → Azure → Email).

[^34]: __MVP (Minimum Viable Product)__ ist das Minimum an Funktionalität, das notwendig ist, um ein Produkt den ersten Benutzern zu zeigen und Feedback zu erhalten.

[^35]: __MLP (Minimum Lovable Product)__ ist eine Weiterentwicklung des MVP, die zusätzlich zur Funktionalität auch eine gute Benutzer-Erfahrung bietet.

[^36]: __MMP (Minimum Marketable Product)__ ist ein Release-Stadium, bei dem das Produkt produktionsreif ist und einen stabilen, zuverlässigen End-to-End-Durchlauf bietet.