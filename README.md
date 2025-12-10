# Azure Subscription Provisioning with Camunda

![Titelbild](./img/Titelbild.png)
*Das Image wurde mit Microsoft Copilot erstellt.*

# Inhaltsverzeichnis

[toc]

&nbsp;

## 1 Einleitung

In dieser Arbeit wird ein Bestellprozess für Azure Subscriptions entwickelt, der die automatisierte Bereitstellung von Subscriptions in Microsoft Azure mithilfe des BPMN-Tools Camunda abbildet. Es handelt sich dabei um den ersten von mir modellierten Prozess dieser Art, der sofern sich das Konzept bewährt, direkt im Betrieb eingesetzt werden soll.

Die Arbeit stützt sich auf das im zweiten Semester des Lehrgangs zum dipl. Informatiker HF mit Vertiefung in Cloud Native erarbeitete Fachwissen und wurde von Marlon Burri als Einzelarbeit konzipiert und umgesetzt.

## 1.1 Behandelte Module

- Geschäftsprozesse (BPMN)
- Microsoft Azure Cloud
- Projektmanagement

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
- Technische Integration von Camunda mit Azure unter Verwendung der Azure REST API, der Azure CLI oder alternativ OpenTofu (Terraform). 
- Aufbau einer SCRUM-basierten Projektstruktur mit Jira für Planung und Sprint-Tracking sowie GitLab für Code, Dokumentation und CI/CD. 
- Erstellung einer vollständigen Projektdokumentation mit Prozessbeschreibung, Architekturübersicht und Lessons Learned. 

## 2.4 Sachmittel

- Microsoft Azure Portal & CLI 
- Camunda Platform (lokal oder SaaS) 
- GitLab (Repository & Wiki) 
- Jira (SCRUM-Board) 
- Visual Studio Code 
- Miro Board
- AI-Tools (Chatgpt, Gemini, Copilot etc.) 
- Python / OpenTofu (optional) 

## 2.5 Vorgaben, Methoden und Werkzeuge

__Projektmethodik:__  

Für die Umsetzung des Projekts wird SCRUM als agile Projektmanagementmethode verwendet. Die Entwicklung erfolgt iterativ, wodurch regelmässig funktionsfähige Zwischenergebnisse entstehen, die überprüft und bei Bedarf angepasst werden können. Nach jedem Sprint werden Reviews und Retrospektiven durchgeführt, um das weitere Vorgehen gezielt zu optimieren und Erfahrungen aus den vorangegangenen Phasen einzubeziehen.

__Projektmanagement:__  

Für die Planung und Steuerung des Projekts wird Jira eingesetzt. Dort werden alle User Stories, Tasks und Sprints gepflegt, um eine klare Struktur und transparente Fortschrittskontrolle zu gewährleisten.

__Versionsverwaltung und Dokumentation:__  

GitLab wird zur Versionsverwaltung, Dokumentation und Nachverfolgung sämtlicher Änderungen verwendet. Alle Projektdateien, Prozessdefinitionen und Skripte werden zentral in einem GitLab-Repository verwaltet. Die Dokumentation des Projekts erfolgt fortlaufend in Markdown-Dateien innerhalb des Repositories und wird mit Commit Messages ergänzt, um die Nachvollziehbarkeit aller Änderungen sicherzustellen. 

__Technische Umsetzung:__  

Camunda wird im Projekt als zentrale Workflow-Engine eingesetzt und über Service Tasks mit Azure verbunden. Die Authentifizierung gegenüber Azure kann auf verschiedene Weise erfolgen. Mittels eines Service Principals, dessen Zugangsdaten (Client ID, Secret, Tenant ID) als Environment Variables sicher hinterlegt werden. Oder mittels der Integration mit dem Azure Key Vault, um Secrets zentral und sicher zu verwalten. Wenn Camunda in Azure läuft, kann optional eine Managed Identity verwendet werden, wodurch keine Secrets mehr manuell gespeichert werden müssen. Damit wird sichergestellt, dass der Camunda-Prozess sicher auf die Azure-API zugreifen kann, um Subscriptions automatisch zu erstellen, ohne sensible Daten im Code oder im Modell abzulegen. Welche Methode letztendlich verwendet wird, werde ich im Verlauf des Projektes noch herausfinden müssen. 

__Prozessmodellierung und Automatisierung:__    

Im Projekt wird der Geschäftsprozess mit Camunda Modeler unter Verwendung des BPMN 2.0 Standards modelliert. Der modellierte Prozess beinhaltet die Beantragung, Genehmigung und automatische Erstellung von Azure Subscriptions. Für die technische Umsetzung der Cloud-Automatisierung werden je nach Szenario die Azure REST API, die Azure CLI oder OpenTofu (Terraform-kompatibel) eingesetzt. Als Code Editor wird Visual Studio Code verwendet. 

__Test und Validierung:__  
  
Das Testing erfolgt während jedem Sprint. Nach der Implementierung einzelner Prozessschritte werden Funktions- und Integrationstests durchgeführt. Am Ende des Projekts werden zusätzlich Testfälle definiert, um den vollständigen End-to-End-Prozess zu prüfen und die korrekte Erstellung der Azure Subscriptions zu validieren.

__Arbeitsumgebung:__

Die Umsetzung des Projekts erfolgt vollständig lokal auf meinem Laptop. Dort entwickle ich den gesamten Terraform-Code und pushte ihn anschliessend in mein GitLab-Repository. Das Terraform-Statefile wird nicht lokal gespeichert, sondern liegt zentral in einem Azure Blob Storage Container. Dadurch spiegelt es jederzeit den aktuellen Stand der bereitgestellten Infrastruktur wider und ermöglicht eine saubere, versionskontrollierte Arbeitsweise. Als Code-Editor nutze ich Visual Studio Code, da er mir eine effiziente Entwicklungsumgebung mit nützlichen Erweiterungen für Terraform, Git und Azure bietet.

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
*Screenshot von meiner Risiko Matrix aus data/RisikoMatrix.xlsx.*

&nbsp;
&nbsp;  

| Risiko-ID | Beschreibung                                                                                  | Wahrscheinlichkeit | Auswirkung   | Risiko-Level | Farbe            | Massnahmen                                                                                 |
|-----------|-----------------------------------------------------------------------------------------------|--------------------|--------------|--------------|------------------|--------------------------------------------------------------------------------------------|
| R1        | Fehlerhafte Modellierung oder Automatisierung im Camunda-Prozess führt zu falscher Ausführung | 1 (niedrig)         | 4 (hoch)     | 4           | 🟡 Mittel          | Sorgfältige Modellierung, Peer-Review, Tests und Simulationen vor Produktivsetzung         |
| R2        | Fehlende oder fehlerhafte Authentifizierung gegenüber Azure                                   | 2 (niedrig)        | 5 (sehr hoch)| 10           | 🟠 Hoch          | Einsatz von Service Principals, Secrets sicher speichern, Authentifizierung testen         |
| R3        | Unsichere Speicherung von Zugangsdaten oder Secrets                                           | 2 (niedrig)        | 5 (sehr hoch)| 10           | 🟠 Hoch          | Verwendung von Azure Key Vault, keine Klartext-Speicherung, Zugriffsbeschränkungen         |
| R4        | Unerwartete Kosten durch fehlerhafte oder unkontrollierte Ressourcenerstellung                | 2 (niedrig)        | 3 (mittel)     | 6            | 🟡 Mittel        | Ressourcen mit Tags versehen, Budget-Alerts setzen, Testumgebung nutzen                   |
| R5        | Zeitverzug durch technische Komplexität oder externe Abhängigkeiten                           | 3 (mittel)         | 3 (mittel)   | 9            | 🟡 Mittel        | Realistische Planung, Pufferzeiten einbauen, regelmässige Status-Checks                   |

&nbsp; 

__SWOT-Analyse:__

Im Rahmen der Konzeptionsphase wurde eine SWOT-Analyse durchgeführt, um die Stärken, Schwächen, Chancen und Risiken des Projekts systematisch zu erfassen. Diese Analyse dient als Grundlage für strategische Entscheidungen im weiteren Verlauf der Arbeit.

![SWOTAnalyse](img/SWOTAnalyse.png)  
*Screenshot von meiner SWOT-Analyse aus data/SWOT_Analyse.xlsx.*


# 3 Projektplan

Für die Semesterarbeit wurde bewusst kein traditioneller Gantt-Projektplan verwendet, da die Umsetzung vollständig nach dem SCRUM-Framework erfolgt. Dieses Vorgehen ermöglicht eine iterative und flexible Arbeitsweise, wodurch sich der Projektplan im Verlauf der Arbeit dynamisch anpassen kann. Die einzelnen Aufgaben wurden als User Stories definiert und in fünf Sprints gegliedert, wobei jeder Sprint ein klar formuliertes Ziel verfolgt.

Zur Planung des Projektablaufs wird in Jira die Timeline verwendet. Diese dient dazu, eine Übersicht und zeitliche Strukturierung der User Stories zu erhalten. Änderungen können flexibel vorgenommen werden, was eine sofortige Anpassung des Plans ermöglicht. Die Jira-Timeline visualisiert diese Änderungen unmittelbar und ermöglicht so einen optimalen Überblick über den Projektverlauf.

**Der Zeitplan für die Projektsprints sieht wie folgt aus:**
| Sprint   | Titel                             | Zeitraum                | Ziel                                                                                                                  |
|----------|-----------------------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Sprint 0 | Setup und Planung                 | 31.10.2025 – 06.11.2025 | Projektinitialisierung (GitLab, Jira, Camunda, Azure-Setup, Backlog-Erstellung)                                       |
| Sprint 1 | Process Design (BPMN)             | 07.11.2025 – 27.11.2025 | Modellierung des Subscription Order Prozesses in Camunda (BPMN), Definition der Prozesslogik und Genehmigungsstruktur |
| Sprint 2 | Azure Integration                 | 28.11.2025 – 18.12.2025 | Technische Integration zwischen Camunda und Azure (REST API / CLI / IaC), Test der Subscription-Erstellung            |
| Sprint 3 | End-to-End Workflow               | 19.12.2025 – 08.01.2025 | Vollständiger End-to-End-Durchlauf des Prozesses, Logging, Fehlerbehandlung, Stabilisierung                           |
| Sprint 4 | Finalisierung und Nachbearbeitung | 09.01.2025 – 28.01.2025 | Abschlussarbeiten, Dokumentation, Präsentationsvorbereitung, Lessons Learned                                          |

Die Release-Planung orientiert sich dabei an den definierten Epics und den jeweiligen Sprints. Von Sprint 1 bis 3 werden die Releases schrittweise entwickelt. Beginnend mit dem Minimum Viable Product (MVP), gefolgt vom Minimum Lovable Product (MLP) und abschliessend dem Minimum Marketable Product (MMP). Diese stufenweise Umsetzung stellt sicher, dass das Projekt kontinuierlich lauffähige Ergebnisse liefert, die schrittweise erweitert und optimiert werden können.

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
| MMP (Minimum Marketable Product) | Sprint 3          | Fertigstellung des Projekts mit Fokus auf Einsatzfähigkeit im Betrieb. Finalisierung der Dokumentation, Tests, Optimierungen und Präsentation der Endlösung. | Produktionsreife, Präsentation, Abschluss           |

&nbsp;

## 3.2 Definition of Ready (DoR)

Die Definition of Ready legt fest, welche Voraussetzungen eine User Story erfüllen muss, damit sie ins Sprint Backlog aufgenommen werden kann. Die DoR Kriterien stellen sicher, dass die User Story technisch planbar, fachlich verstanden und innerhalb des Sprint-Zeitrahmens realistisch Umsetzbar ist. Im Rahmen der Semesterarbeit dient die DoR zudem als Qualitätssicherung für die korrekte Vorbereitung jeder User Story.

* __Inhaltliche Anforderungen:__ Die User Story enthält eine klare Beschreibung nach dem im Scrum Framework definierten Schema und beschreibt den fachlichen oder technischen Mehrwert für das Projekt. Die Akzeptanzkriterien wurden definiert und die User Story trägt messbar zu den übergeordneten Zielen der Semesterarbeit bei. 

* __Technische Anforderungen:__ Alle technischen Abhängigkeiten wurden identifiziert. Externe Abhängigkeiten und benötigte Ressourcen sind, falls erforderlich dokumentiert. Potenzielle Risiken und Blocker wurden erkannt und, sofern möglich, vorab behoben.

* __Planbarkeit:__ Die User Story ist so zugeschnitten, dass sie innerhalb eines Sprints abgeschlossen werden kann. Sie wurde bei Bedarf in Tasks oder Subtasks unterteilt, der Aufwand wurde in Story Points geschätzt und die Priorität über das MVP/MLP/MMP-Label definiert. Die Story wurde im Sprint Planning besprochen.

Die Definition of Ready gilt einheitlich für alle User Storys im Projekt und wird nicht individuell in die Beschreibung eingefügt.

&nbsp;

## 3.3 Definition of Done (DoD)

Die Definition of Done beschreibt die Kriterien, die erfüllt sein müssen, damit eine User Story als vollständig abgeschlossen gilt. Sie stellt sicher, dass alle fachlichen, technischen und dokumentarischen Anforderungen erfüllt sind.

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

Im nächsten Schritt wurden die Sprints im Jira-Board definiert und das Product Backlog mit den erstellten User Storys befüllt. Einige dieser Stories wie beispielsweise [Jira Project Setup](https://marlon-burri.atlassian.net/issues?filter=-7&jql=status%20%3D%20Done%20ORDER%20BY%20updated%20DESC&selectedIssue=S2M-12) wurden direkt auf Done gesetzt, da sie bereits vor Beginn des Sprint Plannings abgeschlossen waren.

Da im Rahmen dieser Semesterarbeit nur eine Person das gesamte Scrum-Team bildet, entfällt ein separates Backlog Refinement. Stattdessen erfolgt die Schätzung der Story Points direkt im Sprint Planning. Zur Aufwandschätzung wurde die Fibonacci-Sequenz verwendet, um die Komplexität der einzelnen User Storys besser vergleichbar zu machen. Dies ist das erste Mal, dass ich diese Methode anwende, da ich im beruflichen Umfeld bisher mit Stundenschätzungen gearbeitet habe.

Der Sprint 0 wurde bewusst als kürzerer Sprint geplant und dauert eine Woche, vom __31. Oktober__ bis __6. November 2025__. In dieser Zeit werden sämtliche organisatorischen und technischen Vorbereitungen getroffen, damit in den folgenden zweiwöchigen Sprints nahtlos mit der eigentlichen Umsetzung des Projekts gestartet werden kann.

![Sprint0Planning](./img/Sprint0Planning.png)
*Screenshot von meinem Sprint 0 Backlog in Jira.*

__Sprint Review:__ 

Von der Projektmanagement-Lehrperson Projektleiter wurde gewünscht, dass zu jedem Sprint ein kurzes Sprint-Review-Video aufgenommen wird und im entsprechenden Teams Channel gepostet wird. In diesem Video wurde jeweils gezeigt, welche Arbeiten im Sprint umgesetzt wurden und wie sich das Projekt seit dem Start weiterentwickelt hat.

Zusammenfassend wurden im Sprint 0 alle notwendigen Vorbereitungen getroffen, damit im ersten produktiven Sprint unmittelbar mit der technischen Umsetzung begonnen werden konnte. Dazu gehörten insbesondere das Setup der benötigten Tools, die Einrichtung relevanter Automatismen und die Erstellung der grundlegenden Dokumentation. Zusätzlich wurde zu Projektbeginn eine Risikoanalyse durchgeführt, um potenzielle Risiken frühzeitig zu identifizieren und geeignete Gegenmassnahmen zu definieren.

Insgesamt war der Sprint 0 jedoch sehr erfolgreich. Alle Sprintziele wurden erreicht, und sämtliche User Storys konnten termingerecht abgeschlossen werden. Mit dem Abschluss dieses ersten Sprints wurde eine stabile Grundlage für den weiteren Projektverlauf geschaffen. Ich bin gespannt, wie sich die Arbeit im weiteren Verlauf entwickelt und welche Herausforderungen und Lernmomente noch auf mich zukommen werden.

Abgeschlossene User Storys:  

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

__Sprint Retrospective:__ 

Die Sprint Retrospective habe ich mithilfe eines vorbereiteten Miro-Board-Templates durchgeführt, basierend auf der Methode Mad, Sad, Glad. Diese Variante eignet sich meiner Meinung nach besonders gut, da sie eine einfache und kompakte Möglichkeit bietet, sowohl positive als auch negative Aspekte des Sprints festzuhalten. Das Template unterstützt eine klare Reflexion und ist gleichzeitig sehr übersichtlich, was die Nachbearbeitung erleichtert.

Für mich war es zunächst etwas ungewohnt, die Story Points nach den Fibonacci-Zahlen zu schätzen, da ich es aus dem Betrieb gewohnt bin, den Aufwand in Stunden zu bestimmen. Es erfordert ein gewisses Umdenken, da man nicht mehr direkt in Zeit, sondern in Komplexität und relativen Aufwand denkt. Mit etwas Übung gewöhnt man sich bestimmt daran.

Ein Punkt, den ich künftig definitiv optimieren möchte, betrifft die Erstellung von Screenshots für die Dokumentation. Um bestimmte Screenshots des Projektmanagements (z. B. Backlog oder Timeline) zu erstellen, musste ich das Backlog teilweise auf den ursprünglichen Stand zurücksetzen. Dadurch wurde die Statistik in der Burndown Chart verfälscht. Das ist zwar nicht gravierend, hätte sich aber mit einer saubereren Planung vermeiden lassen.

![Sprint0Retro](img/Sprint0Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 0.*


### 3.4.2 Sprint 1

Der Sprint 1 ist der erste produktive Sprint der Semesterarbeit, in dem am Ende ein erster Release in Form des Minimum Viable Product (MVP) erwartet wird. In diesem Sprint beginnt die eigentliche Umsetzung, und es werden die ersten Schritte zur Bereitstellung des Produktes vorgenommen. Einige Aufgaben wie die SWOT-Analyse oder das Gantt-Diagramm mussten noch nachträglich ergänzt werden, da deren Notwendigkeit erst nach Abschluss des Sprint 0 für mich klar wurde.

Das Hauptziel dieses Sprints besteht darin, die Camunda-Umgebung erfolgreich bereitzustellen und einen ersten Entwurf des Bestellprozesses zu erstellen. Damit wird die Grundlage für die weitere Ausarbeitung des Systems und die kommenden Sprints gelegt.

__Sprint Planning:__

Wie vor jedem Sprint mussten zunächst die User Storys aufbereitet werden, damit sie die DoR-Kriterien erfüllen und offiziell in den Sprint aufgenommen werden dürfen. Dazu gehört auch die Schätzung der Story Points anhand der Fibonacci-Zahlen. Dieses Mal wurde die User Story [Gantt-Chart](https://marlon-burri.atlassian.net/browse/S2M-53) als mittelmässig eingestuft und mit zwei Story Points bewertet. Im Gegensatz zum vorherigen Sprint vergebe ich nun 2 statt 5 Story Points für eine mittelgrosse Story, da mir die Gesamtzahl der Story Points im Sprint 0 rückblickend etwas zu hoch und dadurch unrealistisch erschien.

Letztlich werden Story Points hauptsächlich dazu genutzt, um die Velocity zu messen, also wie viele Story Points ein Team durchschnittlich pro Sprint bewältigt. Für meine Semesterarbeit ist eine Anpassung dieses Wertes nicht kritisch, sondern eher ein hilfreicher Lernprozess, da ich mich dadurch schrittweise an realistische Schätzmethoden im agilen Arbeiten herantaste.

Der Sprint 1 erstreckt sich vom __7. November__ bis zum __27. November 2025__ und dauert damit eine Woche länger als Sprint 0. Das Ziel des Sprints besteht, wie zuvor beschrieben, darin, ein Minimum Viable Product (MVP) zu entwickeln, welches den ersten funktionsfähigen Entwurf des Bestellprozesses enthält.

![Sprint1Planning](./img/Sprint1Planning.png)
*Screenshot von meinem Sprint 1 Backlog in Jira.*

__Sprint Review:__

Im Sprint Review Video wurde gezeigt, welche Arbeiten im Verlauf des Sprints umgesetzt wurden und ob die zu Beginn definierten Ziele erreicht werden konnten. Das Sprint Ziel konnte vollständig erfüllt werden. Das Grundkonzept des Bestellprozesses wurde erfolgreich modelliert und anschliessend in der mit Terraform bereitgestellten Infrastruktur auf Azure deployed. Dadurch steht nun ein lauffähiger Prozess zur Verfügung, der als solide Basis für weitere Ausbaustufen dient.

Alle für diesen Sprint geplanten User Storys konnten erfolgreich abgeschlossen werden. Die gewählte Schätzung der Story Points erwies sich im Rückblick als angemessen, da der tatsächliche Aufwand in einem guten Verhältnis zur geplanten Komplexität stand. Besonders die Reduktion der Story Points im Vergleich zu Sprint 0 hat sich klar bewährt. Sie führte zu einer realistischeren Planung und verbesserte gleichzeitig die Übersichtlichkeit über den Sprintumfang.

Zusammenfassend konnte Sprint 1 erfolgreich abgeschlossen werden. Das entwickelte MVP bildet eine robuste Grundlage für die kommenden Iterationen, und die gesammelten Erfahrungen im Bereich Aufwandsschätzung und Backlog-Qualität tragen wesentlich zur kontinuierlichen Verbesserung des gesamten Entwicklungsprozesses bei.

Abgeschlossene User Storys:  

* [S2M-21, Camunda Setup](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-21)✅-DONE
* [S2M-39, Solution Design and Concept Draft](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-39)✅-DONE
* [S2M-42, High-Level Architecture Definition](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-42)✅-DONE
* [S2M-52, Product Roadmap](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-52)✅-DONE
* [S2M-53, Gantt-Chart](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-53)✅-DONE
* [S2M-54, SWOT-Analyse](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-54)✅-DONE
* [S2M-70, Feedback Einzelbesprechung](https://marlon-burri.atlassian.net/jira/software/projects/S2M/boards/67?selectedIssue=S2M-70)✅-DONE

![Sprint1Review](img/Sprint1Review.png)  
*Screenshot von meiner Timeline nach dem Sprint 1.*

__Sprint Retrospective:__ 

Für diesen Sprint habe ich für die Retrospektive erneut die Mad, Sad, Glad Methode gewählt, da ich diese Methode bereits im ersten Sprint als sehr strukturiert und übersichtlich empfunden habe. Wie schon in Sprint 0 kam auch dieses Mal wieder das entsprechende Miro-Template zum Einsatz.

Ein Punkt, der mich etwas geärgert hat war, dass ich es erneut nicht geschafft habe, die notwendigen Screenshots für die Dokumentation bereits vor der Umsetzung der einzelnen User Storys zu erstellen. Das ist ein Prozessschritt, den ich künftig definitiv verbessern muss, auch wenn mir die technischen Aufgaben deutlich mehr Freude bereiten, gehört eine saubere Dokumentation nun einmal genauso dazu. Zusätzlich stellte sich die Bereitstellung des Docker Containers in Azure als mühsamer heraus als erwartet. Die neu eingeführten Rate Limits von Docker Hub führten zu Problemen beim Deployen der Container, sodass ich auf einen Workaround zurückgreifen musste, was zusätzliche Zeit kostete.

Trotz dieser Herausforderungen gab es jedoch mehrere Glad-Momente, die den Sprint sehr positiv geprägt haben. Besonders erfreulich war die vollständige Umsetzung der gesamten Infrastruktur als Code, was einen wichtigen Meilenstein im Projekt darstellt und die Zukunftsfähigkeit der Lösung deutlich erhöht. Ein weiterer grosser Erfolg war die Fertigstellung des MVP, das nun als funktionierender Grundbaustein des Bestellprozesses dient. Zudem zeigte sich, dass die Schätzung der Story Points dieses Mal deutlich realistischer und präziser war, was meinen Lernfortschritt im agilen Arbeiten klar widerspiegelt.

Insgesamt war dieser Sprint eine gute Mischung aus technischen Herausforderungen, erkannten Verbesserungspotenzialen und greifbaren Erfolgen, die das Projekt als Ganzes spürbar vorangebracht haben.

![Sprint1Retro](img/Sprint1Retro.png)
*Screenshot vom Miro Board für die Retrospektive des Sprint 0.*

### 3.4.3 Sprint 2

Im Sprint 2 liegt der Fokus auf der technischen Integration zwischen der Camunda-Instanz und Azure. Dabei werden die vorhandenen Schnittstellen geprüft, sowohl für das Frontend in Form eines Bestellformulars als auch für die automatisierte Bereitstellung einer Subscription über Camunda. 

Ziel ist es, bis zum Ende des Sprints ein vollständig funktionsfähiges Minimum Lovable Product (MLP) bereitzustellen, das den bestehenden Bereitstellungsprozess verbessert. Das Sprintziel gilt als erreicht, sobald die Integration zuverlässig funktioniert, erste End-to-End-Tests erfolgreich durchgeführt wurden und bestätigt ist, dass die API-Schnittstellen wie erwartet arbeiten und der Gesamtprozess grundsätzlich abgeschlossen werden kann.

__Sprint Planning:__

Wie üblich wurden die User Storys zu Beginn des Sprints gemäss den DoD-Kriterien aufbereitet, sodass sie ins Sprint Backlog aufgenommen werden konnten. Die Story Points wurden erneut anhand der Fibonacci-Skala geschätzt. Insgesamt umfasst der Sprint 15 Story Points, was in etwa der Planung der vorherigen Sprints entspricht. Sprint 2 läuft vom __28. November__ bis zum __18. Dezember 2025__ und dauert somit rund drei Wochen. Ziel ist es, bis zum Sprintende ein Minimum Lovable Product (MLP) fertigzustellen.

![Sprint2Planning](./img/Sprint2Planning.png)
*Screenshot von meinem Sprint 2 Backlog in Jira.*

__Sprint Review:__

__Sprint Retrospective:__ 

### 3.4.4 Sprint 3

__Sprint Planning:__

__Sprint Review:__

__Sprint Retrospective:__ 

### 3.4.5 Sprint 4

__Sprint Planning:__

__Sprint Review:__

__Sprint Retrospective:__ 

---

# 4 Lösungsdesign

## 4.1 Prozessteckbrief

In meinem Betrieb verwenden wir ein Prozess-Template-Formular, das vor jeder Modellierung eines Prozesses ausgefüllt werden muss. Dieses Formular dient dazu, ein gemeinsames Grundverständnis über den Prozess zu schaffen und eine erste strukturierte Auseinandersetzung mit der Thematik zu ermöglichen. Dabei geht es nicht darum, bereits eine perfekte oder abschliessende Lösung zu definieren, sondern vielmehr darum, zentrale Aspekte wie Ziele, Kunden, Lieferanten, Inputs und Outputs frühzeitig zu klären. Durch die strukturierte Erfassung dieser Informationen werden mögliche Abhängigkeiten, Grenzen oder Herausforderungen bereits vor Beginn der BPMN-Modellierung sichtbar. Das hilft, spätere Anpassungen zu reduzieren und stellt sicher, dass der Prozess sowohl fachlich als auch organisatorisch sauber eingeordnet wird. Da sich das Originalformular in unserem internen Confluence Space befindet, musste es für meine Dokumentation grafisch leicht angepasst werden, damit es sich im Markdown-Format korrekt darstellen lässt. Inhaltlich entspricht es jedoch vollständig dem offiziellen Template aus meinem Betrieb und erfüllt denselben Zweck der Prozessvorbereitung und Klarheitsschaffung.

| Abschnitt | Inhalt |
|----------|--------|
| **Beschreibung / Zweck** | Der Prozess beschreibt die End-to-End-Bestellung einer Azure-Subscription durch einen Kunden. Er stellt sicher, dass alle notwendigen Metadaten erfasst, validiert und geprüft werden, bevor automatisiert eine neue Azure-Subscription erstellt wird. Der Prozess garantiert die Datenqualität (u. a. Kostenstelle, Institut) sowie die Governance-Vorgaben durch einen obligatorischen Approval-Schritt des Cloud-Teams. |
| **Prozess-Ziele** | **1. Validierte und governance-konforme Bestellung:** Eine Azure-Subscription wird nur erstellt, wenn alle Pflichtdaten korrekt sind und die Anfrage vom Cloud-Team genehmigt wurde.<br><br> **2. Vollständige Automatisierung:** Die Subscription-Erstellung erfolgt vollständig automatisiert über eine REST API innerhalb von ein paar Minuten nach Approval.<br><br> **3. Minimierung von Fehlbestellungen:** Ungültige Kostenstellen werden vor Prozessfortschritt erkannt und führen zu einer Fehlermeldung innerhalb des Prozesses und zu einem Rollback.<br><br> **4. Einheitliches Tagging:** Jede Subscription enthält automatisch generierte Tags (responsible, orgunit, initial_costcenter, environment, category). |
| **Start / Trigger** | Der Prozess startet, sobald ein Kunde das Online-Bestellformular absendet. |
| **Ende / Event** | **Erfolgreich:** Subscription erstellt → Bestätigung versendet. <br> **Fehlerfall:** Validierungsfehler oder Ablehnung → Fehlermeldung per Nachricht. |
| **Vorgelagerte Prozesse** | - Benutzeranfrage / Bedarfsermittlung im Institut <br> - Klärung der Kostenstelle und Verantwortlichkeiten intern beim Kunden |
| **Nachgelagerte Prozesse** | - Subscription-Governance anwenden (Policies, Budgets, RBAC) <br> - Lifecycle Management (Monthly Cost Review, Offboarding) <br> - Deployment von initialen Ressourcen (optional) |
| **Lieferanten (Inputgeber)** | **Kunde:** Formulardaten (Responsible, Institut, Kostenstelle, Purpose) <br> **Stammdaten-Datenbank:** Liste gültiger Institute & Kostenstellen <br> **Cloud Team:** Bewilligung / Ablehnung <br> **Azure API:** Erstellung der Subscription |
| **Input** | - Verantwortliche Person (Responsible) <br> - Institut (Dropdown aus Datenbank) <br> - Kostenstelle (Validierung via Datenbank) <br> - Zweck / Environment / Tags <br> - Genehmigung des Cloud Teams |
| **Resultat / Output** | - Erfolgreich erstellte Azure-Subscription inkl. Tags <br> - Automatische Bestellbestätigung an Kunde <br> - Auditierbare Prozess- und Genehmigungshistorie |

__Beispielprozess:__

Für erste Tests und zur Bereitstellung eines MVP wurde ein einfacher Bestellprozess definiert, der die Grundfunktionen des gesamten Azure-Subscription-Bestellprozesses abbildet. Natürlich handelt es sich dabei nicht um die finale Lösung, aber er erfüllt die grundlegenden Anforderungen und Erwartungen an den Bestellprozess.

Dem Startevent wurde ein Formular zugeordnet, das den gesamten Prozess auslöst. Das bedeutet, dass der Prozess erst gestartet wird, sobald das Bestellformular ausgefüllt wurde.

Darüber hinaus wurde der Beispielprozess genutzt, um zu testen, ob das Deployment eines neuen Prozesses auf meiner Docker-Instanz in Azure funktioniert. Dieser Test war ebenfalls erfolgreich.

```mermaid
flowchart TB
    Start[Need for Subscription in Azure] --> Form[Fill out subscription order form]
    Form -->|Order Received| Validate[Validate Input Data]
    Validate --> ValidData{Is the data valid?}
    ValidData -->|Yes| Review[Review of Subscription Request]
    ValidData -->|No| InvalidData[Send Validation Error to Customer]

    Review --> Approval{Approved?}
    Approval -->|Yes| BuildName[Build Subscription Name]
    Approval -->|No| Rejection[Send Rejection Message to Customer]

    BuildName --> Create[Create Azure Subscription]
    Create --> CreateStatus{Creation successful?}
    CreateStatus -->|Yes| Success[Subscription Successfully Created]
    CreateStatus -->|No| ProvisionFailure[Provisioning Failed]
    
    Success --> Confirmation[Send Subscription Confirmation to Customer]
    Confirmation --> End[Process Completed]

    InvalidData --> EndError1[Order Aborted: Invalid Data]
    Rejection --> EndError2[Order Rejected]
    ProvisionFailure --> EndError3[Order Failed: Provisioning Error]
```

&nbsp;

__Bestellformular__

Für den ersten Entwurf wurde ausserdem ein Bestellformular erstellt, das beim Deployment des Prozesses mitgeliefert wird. Dieses Formular erfasst die wichtigsten Informationen des Kunden. Es handelt sich dabei noch nicht um die finale Version. Das Formular wird im Laufe der Arbeit schrittweise erweitert.

![Beispielprozess](./img/Sample_Order_Form.png)
*Ein Beispiel Bestellformular für den ersten Draft des Bestellprozesses.*

## 4.1 Architektur

Die Infrastruktur für die Camunda-Anwendung wird vollständig mit OpenTofu (Terraform) automatisiert aufgebaut und in Microsoft Azure bereitgestellt. Der gesamte Code ist modular aufgebaut und in diesem GitLab-Repository versioniert. Das Terraform State File wird zentral in einem Azure Blob Storage Container gespeichert, um eine konsistente und nachvollziehbare Verwaltung der Infrastruktur zu gewährleisten.

Die Camunda Container Instance läuft in einem isolierten Virtual Network (VNet) mit dem Adressbereich `10.20.7.0/24`. Innerhalb dieses VNets gibt es zwei Subnets: Ein Subnet (`10.20.7.0/26`) ist speziell für die Container Instance reserviert und mit einer Delegation für Azure Container Instances konfiguriert. Das zweite Subnet (`10.20.7.64/26`) steht für zukünftige Erweiterungen zur Verfügung. Der Container erhält keine öffentliche IP-Adresse und ist somit von extern nicht direkt erreichbar. Stattdessen wird eine Private DNS Zone (`camunda.internal`) verwendet, die einen A-Record für `app.camunda.internal` enthält und auf die private IP-Adresse des Containers zeigt. Dadurch bleibt der Name auch bei einem Neustart des Containers stabil, selbst wenn sich die IP ändert.

Für den Zugriff auf die Camunda-Anwendung wird ein Application Gateway eingesetzt, das in einem separaten VNet (Connectivity-VNet) betrieben wird. Dieses VNet wird über VNet-Peering mit dem Camunda-VNet verbunden, sodass das Application Gateway über die Private DNS Zone den internen FQDN `app.camunda.internal` auflösen und auf den Container zugreifen kann. Die Authentifizierung der Container Instance gegenüber der Azure Container Registry erfolgt über eine Managed Identity mit der Rolle `AcrPull`, wodurch keine Passwörter oder Secrets im Code hinterlegt werden müssen. Diese Architektur stellt sicher, dass die Camunda-Anwendung sicher und hochverfügbar betrieben werden kann, ohne direkt aus dem Internet erreichbar zu sein.

Eine detaillierte Dokumentation der Infrastruktur, einschliesslich Code-Struktur, Deployment-Ablauf und Konfigurationsoptionen, befindet sich in `bin/README.md`.

&nbsp;

![Big_Picture](./img/Big_Picture.png)
*Architekturübersicht der Camunda-Infrastruktur in Azure.*

Die Abbildung zeigt den Aufbau der Infrastruktur: Links ist das Connectivity-VNet mit dem Application Gateway zu sehen, der als Einstiegspunkt für externe Anfragen dient. Über VNet-Peering ist es mit dem rechts dargestellten Camunda-VNet verbunden, in dem die Container Instance mit der Camunda-Anwendung läuft. Die Private DNS Zone sorgt für die interne Namensauflösung, sodass das Application Gateway den Container über den stabilen FQDN `app.camunda.internal` erreichen kann. Die Container Registry (ACR) speichert das Docker-Image, auf das die Container Instance über die Managed Identity zugreift. Diese Architektur kombiniert Sicherheit, Modularität und Skalierbarkeit und bildet die Grundlage für den automatisierten Subscription-Bestellprozess.

## 4.2 Technischer Prozessablauf

Der automatisierte Bestellprozess für Azure Subscriptions durchläuft mehrere technische Komponenten, die nahtlos miteinander integriert sind. Der gesamte Ablauf beginnt beim Benutzer, der über ein Webformular eine neue Subscription anfordert, und endet mit der erfolgreichen Erstellung der Subscription in Azure. Die folgende Darstellung zeigt den technischen Ablauf aus Systemperspektive und verdeutlicht die Interaktionen zwischen den einzelnen Komponenten.

```mermaid
flowchart TD
    Start([🧑‍💼 Benutzer startet<br/>Bestellung]) --> Form[📝 Bestellformular<br/>ausfüllen]
    Form --> WebApp[🌐 Static Web App<br/>sendet Daten]
    
    WebApp --> StartFunc[⚡ Azure Function<br/>startet Prozess]
    StartFunc --> Camunda[🔄 Camunda Workflow]
    
    Camunda --> Validate{✅ Daten<br/>gültig?}
    Validate -->|Ja| Approval{👤 Manuelle<br/>Genehmigung}
    Validate -->|Nein| Error1[❌ Fehler:<br/>Ungültige Daten]
    
    Approval -->|Genehmigt| CreateFunc[⚡ Azure Function<br/>erstellt Subscription]
    Approval -->|Abgelehnt| Error2[❌ Bestellung<br/>abgelehnt]
    
    CreateFunc --> AzureAPI[☁️ Azure API<br/>provisioniert]
    AzureAPI --> Success[✅ Subscription<br/>erfolgreich erstellt]
    
    Success --> Notify[📧 Bestätigung<br/>an Benutzer]
    Error1 --> Notify
    Error2 --> Notify
    
    Notify --> End([✔️ Prozess<br/>abgeschlossen])

    style Start fill:#e1f5ff
    style Success fill:#d4edda
    style Error1 fill:#f8d7da
    style Error2 fill:#f8d7da
    style Approval fill:#fff3cd
    style End fill:#d4edda
```

*Vereinfachter Ablauf des Azure Subscription Bestellprozesses.*

Der Ablauf lässt sich in folgende Phasen unterteilen:

1. **Bestellung erfassen:** Der Benutzer füllt das Bestellformular in der Static Web App aus und sendet die Anfrage ab. Das Formular validiert die Eingaben clientseitig, bevor die Daten an die Azure Function übermittelt werden.

2. **Prozess starten:** Die Azure Function `start_process` empfängt die Bestelldaten, führt eine serverseitige Validierung durch und startet einen neuen Camunda-Prozess über die REST API. Dabei werden alle relevanten Bestellinformationen als Prozessvariablen übergeben.

3. **Workflow-Ausführung:** Der Camunda-Prozess durchläuft mehrere Tasks: Zunächst erfolgt eine automatische Eingabevalidierung, gefolgt von einem manuellen Genehmigungsschritt (Manual Approval Task). Nach erfolgter Genehmigung wird der Subscription-Name nach definierten Namenskonventionen generiert.

4. **Subscription erstellen:** Ein HTTP Service Task in Camunda ruft die Azure Function `create_subscription` auf. Diese Function authentifiziert sich über eine Managed Identity gegenüber Azure und sendet einen PUT-Request an die Azure Management API (Subscription Alias API). Die API startet den Provisionierungsprozess und gibt sofort einen 202 Accepted Status zurück.

5. **Status überwachen:** Die `create_subscription` Function führt ein Polling durch, um den Provisionierungsstatus zu überwachen. Sobald die Subscription erfolgreich erstellt wurde (Status: Provisioned), werden die Subscription-ID und weitere Details zurück an Camunda übergeben.

6. **Abschluss:** Nach erfolgreicher Erstellung wird der Prozess abgeschlossen und die Bestätigung über die gesamte Aufrufkette zurück an den Benutzer übermittelt. Das Frontend zeigt eine Erfolgsmeldung mit der Process Instance ID an, über die der Benutzer den Status der Bestellung jederzeit nachverfolgen kann.

Diese Architektur ermöglicht eine vollständige Entkopplung der einzelnen Komponenten und stellt sicher, dass jeder Schritt nachvollziehbar protokolliert wird. Die Verwendung von Managed Identities eliminiert die Notwendigkeit, Secrets manuell zu verwalten, und erhöht somit die Sicherheit der gesamten Lösung.

&nbsp;

# 5 Umsetzung

Dieser Abschnitt beschreibt die technische Umsetzung des automatisierten Subscription-Bestellprozesses. Die Lösung besteht aus mehreren zusammenspielenden Komponenten, die im Folgenden detailliert erläutert werden. Dabei wird sowohl auf die Infrastruktur, die Prozessmodellierung als auch auf die Deployment-Pipeline eingegangen.

## 5.1 Übersicht der Systemarchitektur

Die Gesamtlösung besteht aus folgenden Hauptkomponenten:

1. **Camunda Platform (Docker Container):** Zentrale Workflow-Engine, die den BPMN-Prozess ausführt
2. **Azure Functions (Python):** Serverlose Funktionen für API-Integration und externe Aufgaben
3. **Static Web App:** Öffentlich zugängliches Frontend für Bestellformular
4. **PostgreSQL Datenbank:** Persistente Speicherung der Prozesshistorie und -variablen
5. **Infrastructure as Code (OpenTofu/Terraform):** Automatisierte Bereitstellung aller Azure-Ressourcen
6. **GitLab CI/CD Pipeline:** Automatisches Deployment von Code und Infrastruktur

Diese Komponenten arbeiten nach dem **External Task Pattern** zusammen, bei dem Camunda als Orchestrator fungiert und Azure Functions asynchron Aufgaben abholen und verarbeiten.

### Architektur-Prinzipien

Im Verlauf von Sprint 2 wurde die ursprüngliche Architektur grundlegend überarbeitet. Der initiale Entwurf sah fünf Azure Functions vor, die über HTTP Service Tasks direkt aus Camunda aufgerufen wurden. Diese Architektur erwies sich jedoch als zu Azure-lastig und nutzte die Stärken von Camunda nicht optimal aus.

**Entscheidung für External Task Pattern:**

Die finale Architektur folgt einem **Camunda-fokussierten Ansatz (ca. 80% Camunda, 20% Azure)** mit folgenden Vorteilen:

- **Lose Kopplung:** Camunda kennt nur Topics, nicht die konkrete Azure-Infrastruktur
- **Pull statt Push:** Functions holen sich Arbeit ab, statt aufgerufen zu werden
- **Bessere Skalierbarkeit:** Mehrere Worker können parallel auf dasselbe Topic zugreifen
- **Robuste Fehlerbehandlung:** Tasks können wiederholt werden, ohne den Prozess zu blockieren
- **Einfachere Wartung:** Nur 2 statt 5 Azure Functions erforderlich

**Wichtige Deployment-Konfiguration:**

Die Azure Functions werden mit dem **Azure Functions v2 Programming Model** deployed und benötigen folgende kritische App Settings:

- `FUNCTIONS_EXTENSION_VERSION=~4` - Verwendet Extension Bundle v4
- `FUNCTIONS_WORKER_RUNTIME=python` - Python Runtime
- `AzureWebJobsStorage` - Erforderlich für Function App Runtime
- `SCM_DO_BUILD_DURING_DEPLOYMENT=true` - Aktiviert Oryx Build während Deployment
- `ENABLE_ORYX_BUILD=true` - Ermöglicht automatisches Dependency-Management

Das Deployment erfolgt mit `--build-remote` Flag, damit Azure die Python-Dependencies automatisch installiert und die Functions korrekt registriert werden.

## 5.2 Infrastructure as Code mit OpenTofu

Die gesamte Azure-Infrastruktur wird als Code definiert und mit **OpenTofu** (Terraform-kompatibler Fork) verwaltet. Dies ermöglicht eine reproduzierbare, versionierte und automatisierte Bereitstellung aller benötigten Cloud-Ressourcen.

### 5.2.1 Repository-Struktur

Das Repository ist in zwei Terraform-Bereiche gegliedert:

```
subscription-order-camunda/
├── bootstrap/              # Einmalige Admin-Infrastruktur
│   ├── main.tf            # Service Principal & Storage Account
│   ├── backend.tf         # Lokaler State (lokal ausgeführt)
│   └── modules/
│       └── service_principal/
├── bin/                   # Hauptinfrastruktur (CI/CD deployed)
│   ├── main.tf           # Resource Groups, VNet, Container, Functions
│   ├── backend.tf        # Remote State (Azure Blob Storage)
│   ├── providers.tf      # Azure Provider Konfiguration
│   └── modules/          # Wiederverwendbare Module
│       ├── container/
│       ├── postgres/
│       ├── function_app/
│       ├── vnet/
│       └── ...
└── .gitlab-ci.yml        # CI/CD Pipeline Definition
```

### 5.2.2 Bootstrap-Infrastruktur (`bootstrap/`)

Die Bootstrap-Umgebung wird **einmalig lokal von einem Admin-Account** deployed und bildet die Grundlage für die CI/CD-Pipeline:

**Komponenten:**

1. **Service Principal:** Zentrale Identität für GitLab CI/CD mit folgenden Berechtigungen:
   - Contributor-Rolle auf der Management Subscription (für Subscription-Erstellung)
   - Contributor-Rolle auf der Target Subscription (für Infrastruktur-Deployment)
   
2. **Storage Account mit Blob Container:** 
   - Remote State Backend für Terraform State Files
   - Blob Lease für State Locking (verhindert parallele Änderungen)
   - Versionierung aktiviert für Rollback-Fähigkeit

3. **Azure Key Vault:**
   - Sichere Speicherung des Service Principal Client Secrets
   - PostgreSQL Admin-Passwörter
   - Andere sensible Konfigurationswerte

**Wichtig:** Diese Infrastruktur wird **nicht** über GitLab CI/CD verwaltet, da sie privilegierte Admin-Rechte erfordert. Sie wird manuell über `tofu apply` bereitgestellt.

### 5.2.3 Haupt-Infrastruktur (`bin/`)

Die produktive Infrastruktur wird vollständig über **GitLab CI/CD** verwaltet und bei jedem Push auf den `main`-Branch automatisch deployed:

**Kern-Ressourcen:**

| Ressource | Beschreibung | Modul |
|-----------|--------------|-------|
| **Resource Group** | Logischer Container für alle Ressourcen | `modules/resource_group` |
| **Virtual Network** | Privates Netzwerk (10.20.7.0/24) mit 2 Subnets | `modules/vnet` |
| **Container Registry** | Docker Image Registry für Custom Camunda Image | `modules/container` |
| **Container Instance** | Camunda Platform 7.23.0 mit PostgreSQL Backend | `modules/container` |
| **PostgreSQL Server** | Flexible Server für Prozess-Persistenz | `modules/postgres` |
| **Function App** | Python 3.11 Runtime für 2 Azure Functions | `modules/function_app` |
| **Static Web App** | Frontend Hosting (HTML/CSS/JS) | `modules/web_app` |
| **Application Insights** | Monitoring und Logging aller Komponenten | Integriert |
| **Private DNS Zone** | `camunda.internal` für stabilen FQDN | `modules/private_dns` |

**Modularisierung:**

Jede Ressource ist als wiederverwendbares Terraform-Modul strukturiert:

```hcl
# Beispiel: modules/container/main.tf (vereinfacht)
resource "azurerm_container_group" "camunda" {
  name                = var.container_name
  location            = var.location
  resource_group_name = var.resource_group_name
  os_type             = "Linux"
  
  container {
    name   = "camunda"
    image  = "${var.acr_login_server}/camunda-custom:latest"
    cpu    = "2.0"
    memory = "4.0"
    
    environment_variables = {
      DB_DRIVER   = "org.postgresql.Driver"
      DB_URL      = var.db_connection_string
      DB_USERNAME = var.db_username
    }
  }
  
  identity {
    type = "UserAssigned"
    identity_ids = [var.managed_identity_id]
  }
}
```

**Vorteile dieser Struktur:**

- **Reproduzierbarkeit:** Komplette Infrastruktur kann jederzeit neu erstellt werden
- **Versionierung:** Alle Änderungen sind in Git nachvollziehbar
- **Wiederverwendbarkeit:** Module können in anderen Projekten genutzt werden
- **Testbarkeit:** Entwicklungs- und Produktionsumgebung identisch aufgebaut

## 5.3 BPMN-Prozessmodellierung mit Camunda

Der Subscription-Bestellprozess wurde nach **BPMN 2.0** Standard modelliert und im Verlauf der Entwicklung mehrfach vereinfacht. Die finale Version (Version 5) nutzt das **External Task Pattern**, wodurch eine lose Kopplung zwischen Camunda und Azure Functions erreicht wird.

### 5.3.1 Prozess-Evolution: Von komplex zu einfach

**Original-Entwurf (Version 1-3):**
- 5 Service Tasks mit HTTP Connector
- 4 separate HTML-Formulare im `/app/forms/` Ordner
- Komplexe Notification-Tasks für E-Mail-Versand
- Validierungs- und Fehlerbehandlungs-Tasks

**Final Version 5:**
- 3 Kern-Tasks (1 User Task, 1 External Task, 1 Gateway)
- Integriertes Camunda-Formular (embedded form)
- Keine Notifications (können später hinzugefügt werden)
- Fokus auf Hauptfunktionalität

### 5.3.2 BPMN-Struktur der finalen Version

**Prozess-Key:** `SubscriptionOrderProcess_Final`

**Prozess-Elemente:**

```mermaid
flowchart LR
    Start([Start]) --> Approve[User Task:<br/>Approve Subscription]
    Approve --> Gateway{Approved?}
    Gateway -->|Yes| External[External Task:<br/>Create Subscription<br/>Topic: create-azure-subscription]
    Gateway -->|No| Rejected([End: Rejected])
    External --> Success([End: Success])
```

**1. Start Event**
- Prozess wird über REST API gestartet (kein Form-Key)
- Prozessvariablen werden von Frontend via `start_process` Function übergeben

**2. User Task: Task_ApproveSubscription**
- **Assignee:** `cloud-services-team` (Gruppe in Camunda)
- **Embedded Form:** Genehmigungsformular direkt im BPMN definiert
- **Output:** Boolean-Variable `approved` (true/false)
- **UI:** Wird in Camunda Tasklist angezeigt und manuell bearbeitet

**Beispiel Embedded Form Definition:**

```xml
<bpmn:userTask id="Task_ApproveSubscription" name="Review Subscription Request">
  <bpmn:extensionElements>
    <camunda:formData>
      <camunda:formField id="subscriptionName" label="Subscription Name" type="string">
        <camunda:properties>
          <camunda:property id="readonly" value="true" />
        </camunda:properties>
      </camunda:formField>
      <camunda:formField id="approved" label="Approve Request?" type="boolean" />
      <camunda:formField id="comments" label="Comments" type="string" />
    </camunda:formData>
  </bpmn:extensionElements>
</bpmn:userTask>
```

**3. Exclusive Gateway: Approved?**
- **Condition:** `${approved == true}`
- Routing basierend auf Genehmigungsentscheidung
- Keine komplexe Logik, nur einfache Boolean-Prüfung

**4. External Task: Task_CreateSubscription**
- **Type:** `external`
- **Topic:** `create-azure-subscription`
- **Keine HTTP-Konfiguration erforderlich** (im Gegensatz zu Service Tasks)
- Wird von Azure Function `subscription_worker` abgeholt

**Camunda BPMN Definition (vereinfacht):**

```xml
<bpmn:serviceTask id="Task_CreateSubscription" name="Create Azure Subscription">
  <bpmn:extensionElements>
    <camunda:type>external</camunda:type>
    <camunda:topic>create-azure-subscription</camunda:topic>
  </bpmn:extensionElements>
</bpmn:serviceTask>
```

### 5.3.3 Deployment des BPMN-Prozesses

Der BPMN-Prozess wird auf zwei Arten deployed:

**Methode 1: Automatisches Deployment beim Container-Start**

Das Custom Camunda Docker Image enthält die BPMN-Datei im `resources/` Verzeichnis:

```dockerfile
FROM camunda/camunda-bpm-platform:7.23.0

# BPMN wird beim Start automatisch deployed
COPY lib/Subscription_Order_Process_Final.bpmn /camunda/configuration/resources/

# Frontend wird in Webapps-Verzeichnis kopiert
COPY frontend/ /camunda/webapps/frontend/
```

**Methode 2: REST API Deployment (für Updates)**

Die GitLab Pipeline deployed Updates über die Camunda REST API:

```bash
# Pipeline-Schritt: deploy-bpmn
curl -X POST \
  -F "deployment-name=Subscription Order Process v${CI_COMMIT_SHORT_SHA}" \
  -F "deployment-source=GitLab CI/CD" \
  -F "data=@lib/Subscription_Order_Process_Final.bpmn" \
  http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest/deployment/create
```

**Vorteile:**
- BPMN-Updates ohne Container-Neustart möglich
- Versionierung in Camunda automatisch (Deployment ID)
- Rollback zu früheren Versionen über Camunda Cockpit möglich

### 5.3.4 Warum External Task Pattern?

Das External Task Pattern bietet entscheidende Vorteile gegenüber HTTP Service Tasks:

| Aspekt | HTTP Service Task | External Task Pattern |
|--------|-------------------|------------------------|
| **Kopplung** | Tight (Camunda muss URL kennen) | Loose (nur Topic-Name) |
| **Aufrufrichtung** | Push (Camunda ruft auf) | Pull (Worker holt ab) |
| **Fehlerbehandlung** | Komplexe Timeouts & Retries | Automatisches Re-Locking |
| **Skalierung** | 1:1 Verhältnis | N Worker pro Topic möglich |
| **Deployment** | URL-Änderungen erfordern BPMN-Update | Nur Worker-Code ändern |

**Praxisbeispiel:**

```python
# subscription_worker holt sich Tasks alle 30 Sekunden
tasks = client.fetch_and_lock_tasks(
    worker_id="subscription-worker-01",
    topics=["create-azure-subscription"],
    lock_duration=60000  # Lock für 60 Sekunden
)

# Camunda "hält" den Task, bis Worker ihn abschließt oder Lock abläuft
# Bei Absturz wird Task automatisch wieder verfügbar
```

## 5.4 Azure Functions: Backend-Integration

Die Azure Functions bilden die Brücke zwischen dem öffentlichen Frontend und der internen Camunda-Instanz. Nach mehrfachem Refactoring wurde die Anzahl der Functions von ursprünglich 5 auf **2 Functions** reduziert.

### 5.4.1 Migration zu Azure Functions v2 Programming Model

Ein kritischer Punkt während der Entwicklung war die Migration von **Azure Functions v1** (function.json-basiert) zu **v2** (decorator-basiert). Die ursprüngliche Implementierung verwendete das v1-Modell:

**v1-Ansatz (funktionierte nicht):**
```python
# app/functions/start_process/__init__.py
def main(req: func.HttpRequest) -> func.HttpResponse:
    # Function-Logik
    pass
```

**Problem:** Azure Functions v2 mit Extension Bundle 4.x erwartet Decorators statt `function.json`-Dateien. Die Functions wurden zwar deployed, aber nicht gefunden (HTTP 404).

**v2-Lösung (funktioniert):**
```python
# app/function_app.py
import azure.functions as func

app = func.FunctionApp()

@app.function_name(name="StartProcess")
@app.route(route="start_process", methods=["POST"], auth_level=func.AuthLevel.FUNCTION)
def start_process_handler(req: func.HttpRequest) -> func.HttpResponse:
    # Function-Logik
    pass
```

**Vorteil:** Alle Functions in einer einzigen `function_app.py` Datei → Einfacher zu deployen und zu warten.

### 5.4.2 Function 1: StartProcess (HTTP Trigger)

**Zweck:** Öffentlicher API-Endpunkt für das Frontend, um Camunda-Prozesse zu starten

**Trigger:** HTTP POST auf `/api/start_process`

**Ablauf:**
1. Empfängt JSON-Formulardaten vom Frontend
2. Validiert Eingaben (Server-seitig)
3. Formatiert Daten für Camunda REST API (Variables-Wrapper)
4. Startet Prozess via POST zu `/engine-rest/process-definition/key/SubscriptionOrderProcess_Final/start`
5. Gibt Process Instance ID zurück

**Code-Struktur:**

```python
@app.function_name(name="StartProcess")
@app.route(route="start_process", methods=["POST"], auth_level=func.AuthLevel.FUNCTION)
def start_process_handler(req: func.HttpRequest) -> func.HttpResponse:
    """Public API endpoint to start Camunda process from frontend"""
    
    camunda_url = os.environ.get('CAMUNDA_URL')
    start_process_url = f"{camunda_url}/process-definition/key/SubscriptionOrderProcess_Final/start"
    
    try:
        data = req.get_json()
        
        # Camunda erwartet Variables in diesem Format:
        camunda_payload = {
            "variables": {
                "subscriptionName": {"value": data.get("subscriptionName"), "type": "String"},
                "environment": {"value": data.get("environment"), "type": "String"},
                "costCenter": {"value": data.get("costCenter"), "type": "String"},
                # ... weitere Variablen
            }
        }
        
        response = requests.post(start_process_url, json=camunda_payload, timeout=30)
        
        if response.ok:
            result = response.json()
            return func.HttpResponse(
                json.dumps({"processInstanceId": result.get("id"), "success": True}),
                status_code=200,
                mimetype="application/json"
            )
        else:
            # Fehlerbehandlung
            return func.HttpResponse(
                json.dumps({"error": "Camunda error", "success": False}),
                status_code=response.status_code,
                mimetype="application/json"
            )
            
    except Exception as e:
        logging.error(f"Error: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": str(e), "success": False}),
            status_code=500,
            mimetype="application/json"
        )
```

**Wichtige Konfiguration:**

- **CORS:** Static Web App Hostname wird automatisch in Allowed Origins eingetragen (via Pipeline)
- **Auth Level:** `FUNCTION` → Erfordert Function Key im Request Header
- **Timeout:** 30 Sekunden für Camunda REST API Call

### 5.4.3 Function 2: SubscriptionWorker (Timer Trigger)

**Zweck:** External Task Worker, der alle 30 Sekunden bei Camunda nach Aufgaben fragt

**Trigger:** Timer (`*/30 * * * * *` = alle 30 Sekunden)

**Ablauf:**
1. Sendet `fetch-and-lock` Request an Camunda
2. Empfängt 0-N External Tasks mit Topic `create-azure-subscription`
3. Verarbeitet jeden Task:
   - Extrahiert Prozessvariablen (subscriptionName, workload, etc.)
   - Erstellt Azure Subscription (aktuell simuliert)
   - Meldet Erfolg/Fehler zurück an Camunda
4. Camunda aktualisiert Prozess-Status

**Code-Struktur:**

```python
@app.function_name(name="SubscriptionWorker")
@app.timer_trigger(schedule="*/30 * * * * *", arg_name="mytimer", run_on_startup=False)
def subscription_worker_handler(mytimer: func.TimerRequest) -> None:
    """External Task Worker - Polls Camunda every 30 seconds"""
    
    worker = CamundaExternalTaskWorker(CAMUNDA_URL, WORKER_ID)
    tasks = worker.fetch_and_lock(TOPIC_NAME, LOCK_DURATION)
    
    if not tasks:
        logger.info("No tasks available")
        return
    
    logger.info(f"Found {len(tasks)} task(s)")
    
    for task in tasks:
        process_subscription_task(task, worker)

def process_subscription_task(task: Dict, worker: CamundaExternalTaskWorker):
    """Process a single subscription creation task"""
    task_id = task.get("id")
    variables = task.get("variables", {})
    
    subscription_name = variables.get("subscriptionName", {}).get("value")
    workload = variables.get("workload", {}).get("value", "DevTest")
    
    try:
        # Subscription erstellen (aktuell simuliert)
        result = create_azure_subscription(subscription_name, workload)
        
        # Task als erfolgreich melden
        worker.complete_task(task_id, {
            "subscriptionId": result["subscriptionId"],
            "subscriptionStatus": "Active",
            "message": f"Subscription '{subscription_name}' created successfully"
        })
        
    except Exception as e:
        # Task als fehlgeschlagen melden (mit Retries)
        worker.fail_task(task_id, str(e), retries=3)
```

**CamundaExternalTaskWorker Helper-Klasse:**

```python
class CamundaExternalTaskWorker:
    def __init__(self, base_url: str, worker_id: str):
        self.base_url = base_url
        self.worker_id = worker_id
        self.fetch_url = f"{base_url}/external-task/fetchAndLock"
    
    def fetch_and_lock(self, topic: str, lock_duration: int) -> list:
        """Holt External Tasks von Camunda und lockt sie für diesen Worker"""
        payload = {
            "workerId": self.worker_id,
            "maxTasks": 10,
            "topics": [{
                "topicName": topic,
                "lockDuration": lock_duration,
                "variables": ["subscriptionName", "workload", "responsible"]
            }]
        }
        
        response = requests.post(self.fetch_url, json=payload, timeout=10)
        return response.json() if response.ok else []
    
    def complete_task(self, task_id: str, variables: Dict):
        """Meldet Task-Abschluss an Camunda"""
        url = f"{self.base_url}/external-task/{task_id}/complete"
        payload = {
            "workerId": self.worker_id,
            "variables": self._format_variables(variables)
        }
        requests.post(url, json=payload)
    
    def fail_task(self, task_id: str, error_message: str, retries: int = 3):
        """Meldet Task-Fehler an Camunda (mit Retry-Möglichkeit)"""
        url = f"{self.base_url}/external-task/{task_id}/failure"
        payload = {
            "workerId": self.worker_id,
            "errorMessage": error_message,
            "retries": retries,
            "retryTimeout": 10000  # 10 Sekunden bis zum nächsten Versuch
        }
        requests.post(url, json=payload)
```

### 5.4.4 Entfernte Functions (Refactoring-Ergebnis)

Folgende 3 Functions aus dem Original-Entwurf wurden entfernt:

| Function | Ursprünglicher Zweck | Ersetzt durch |
|----------|----------------------|---------------|
| `approve_task` | Task-Completion via API | Camunda Tasklist UI (manuelle Genehmigung) |
| `get_pending_approvals` | Liste offener Tasks abrufen | Camunda Tasklist UI |
| `create_subscription` | HTTP Service Task für Subscription-Erstellung | `subscription_worker` External Task Worker |

**Begründung:** Diese Functions waren Teil des HTTP Service Task-Ansatzes und wurden durch das External Task Pattern oder native Camunda-Features überflüssig.

Das Frontend wurde bewusst als **öffentlich zugängliche Webanwendung** konzipiert, um einen Self-Service-Bestellprozess ohne Camunda-Login zu ermöglichen. Dies unterscheidet sich vom ursprünglichen Konzept, bei dem Benutzer sich in Camunda Tasklist einloggen mussten.

### Technologie-Stack:
- **HTML5:** Semantisches Markup mit Accessibility-Features
- **Tailwind CSS:** Utility-First CSS Framework (via CDN) für responsives Design
- **Vanilla JavaScript:** Keine zusätzlichen Frameworks, direkte REST API Integration

### Architektur:
```
frontend/
├── index.html       # Bestellformular mit Contoso corporate design
├── script.js        # REST API Integration mit start_process Function
└── staticwebapp.config.json  # Azure Static Web App Konfiguration
```

### Wichtiger Ablauf:

1. **Benutzer füllt Formular aus** (subscriptionName, environment, costCenter, purpose, requestedBy)
2. **Frontend sendet POST Request** an Azure Function `start_process`:

```javascript
// frontend/script.js (vereinfacht)
async function submitForm(formData) {
    const response = await fetch(`${API_BASE_URL}/api/start_process`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
    });
    
    const result = await response.json();
    // Zeigt Process Instance ID an → Benutzer kann Status verfolgen
    displaySuccess(`Bestellung erfolgreich! Process ID: ${result.processInstanceId}`);
}
```

3. **start_process Function startet Camunda-Prozess** über Camunda REST API:

```python
# app/functions/start_process/__init__.py (vereinfacht)
import azure.functions as func
from ..shared.camunda_client import CamundaClient

@app.route(route="start_process", methods=["POST"])
def start_process(req: func.HttpRequest) -> func.HttpResponse:
    """Public endpoint to start Camunda process without authentication."""
    
    try:
        # Parse request body
        req_body = req.get_json()
        
        # Start Camunda process
        client = CamundaClient()
        result = client.start_process(
            process_key="SubscriptionOrderProcess_Final",
            variables={
                "subscriptionName": req_body.get("subscriptionName"),
                "environment": req_body.get("environment"),
                "costCenter": req_body.get("costCenter"),
                "purpose": req_body.get("purpose"),
                "requestedBy": req_body.get("requestedBy")
            }
        )
        
        return func.HttpResponse(
            json.dumps({"processInstanceId": result["id"]}),
            mimetype="application/json",
            status_code=200
        )
    except Exception as e:
        return func.HttpResponse(f"Error: {str(e)}", status_code=500)
```

**Vorteil dieser Architektur:** Endbenutzer müssen sich nicht in Camunda einloggen. Das Bestellformular ist öffentlich über die Static Web App erreichbar. Die Genehmigung erfolgt dann intern im Camunda Tasklist durch das Cloud Services Team.

## 5.4 Azure Functions Backend: Minimalistische Integration

Das Backend wurde von ursprünglich **5 Azure Functions** auf nur noch **2 Functions** reduziert, um den Fokus auf Camunda zu legen:

### Function App Struktur:
```
app/
├── host.json
├── requirements.txt
└── functions/
    ├── start_process/            # Öffentlicher API-Einstieg für Frontend
    ├── subscription_worker/      # External Task Worker (Timer Trigger)
    └── shared/
        ├── camunda_client.py     # Wiederverwendbare Camunda REST API Wrapper
        └── camunda_delegates.py  # (Legacy, nicht mehr verwendet)
```

### Entfernte Functions (Sprint 2 Refactoring):

Die folgenden 3 Functions wurden entfernt, da ihre Funktionalität entweder in Camunda selbst oder im `subscription_worker` konsolidiert wurde:

- ❌ **approve_task** - Nicht mehr nötig, da Genehmigung direkt in Camunda Tasklist erfolgt
- ❌ **get_pending_approvals** - Ersetzt durch Camunda Tasklist UI
- ❌ **create_subscription** - Logik in `subscription_worker` integriert

### Vorteile der Reduktion:

1. **Weniger Deployment-Komplexität:** Nur 2 statt 5 Functions zu verwalten
2. **Bessere Entkopplung:** External Task Pattern statt HTTP Service Tasks
3. **Klarere Verantwortlichkeiten:** 
   - `start_process` = Public API Gateway
   - `subscription_worker` = Asynchrone Automation
4. **Kostenoptimierung:** Weniger Functions = weniger Consumption-Kosten

### Deployment via GitLab CI/CD:

Die Functions werden als **Deployment Package** (ZIP) deployed:

```yaml
# .gitlab-ci.yml (vereinfacht)
deploy-function-app:
  stage: deploy-function-app
  script:
    # 1. Prepare package structure
    - mkdir -p function-deploy
    - cp app/host.json app/requirements.txt function-deploy/
    - cp -r app/functions function-deploy/
    - rm -rf function-deploy/functions/{approve_task,get_pending_approvals,create_subscription}
    
    # 2. Create ZIP package
    - cd function-deploy
    - zip -r ../function-app.zip . -x "*.pyc" -x "__pycache__/*" -x ".venv/*"
    
    # 3. Deploy to Azure
    - |
      az functionapp deployment source config-zip \
        --name "${FUNCTION_APP_NAME}" \
        --resource-group "${AZURE_RESOURCE_GROUP}" \
        --src function-app.zip \
        --timeout 600 || \
      az functionapp deployment source config-zip \
        --name "${FUNCTION_APP_NAME}" \
        --resource-group "${AZURE_RESOURCE_GROUP}" \
        --src function-app.zip \
        --build-remote
```

**Wichtig:** Der Deployment-Prozess nutzt einen Fallback-Mechanismus (`--build-remote`), um auch bei Timeout-Problemen ein robustes Deployment zu gewährleisten.

## 5.5 GitLab CI/CD Pipeline: 7-stufiger Deployment-Prozess

Die vollständige Deployment-Pipeline ist in `.gitlab-ci.yml` definiert und wurde speziell für **manuelles Triggering** konfiguriert, um GitLab CI/CD Minuten zu sparen (wichtig für Sprint 2 Deadline):

### Pipeline Trigger:
```yaml
workflow:
  rules:
    - if: '$TRIGGER_PIPELINE == "true"'
      when: always
    - when: never
```

**Manuelle Auslösung:** Pipeline läuft nur, wenn die Variable `TRIGGER_PIPELINE=true` in GitLab CI/CD Settings gesetzt ist.

### Pipeline Architecture (7 Stages):

```
validate → plan → apply → build-container → deploy-bpmn
                              ↓                 
                    deploy-function-app
                              ↓
                     deploy-static-web-app
```

### Stage Details:

**1. validate** - OpenTofu Validation
- `tofu fmt -recursive` (Code Formatting Check)
- `tofu init` (Provider & Module Download)
- `tofu validate` (Syntax & Configuration Check)
- **Artifacts:** `.terraform/`, `.terraform.lock.hcl`

**2. plan** - Terraform Plan Generation
- `tofu plan -out=tfplan` (Execution Plan)
- `tofu show -no-color tfplan > plan.txt` (Human-readable Plan)
- **Artifacts:** `tfplan`, `plan.txt` (1 week retention)

**3. apply** - Infrastructure Deployment
- `tofu apply -auto-approve tfplan` (Nur auf `main` Branch)
- Erstellt alle Azure-Ressourcen (VNet, Container, PostgreSQL, Function App, Static Web App)
- **Artifacts:** Terraform State (in Azure Blob Storage)

**4. build-container** - Docker Image Build & Push
- Baut Custom Camunda Container mit Frontend und BPMN
- Pushed Image zu Azure Container Registry
- **Dockerfile:**
  ```dockerfile
  FROM camunda/camunda-bpm-platform:7.23.0
  COPY lib/Subscription_Order_Process_Final.bpmn /camunda/configuration/resources/
  COPY frontend/ /camunda/webapps/frontend/
  ```

**5. deploy-bpmn** - BPMN Process Deployment
- Startet Container Instance neu, um neues Image zu laden
- Camunda deployed BPMN automatisch beim Start
- **Wartet 60 Sekunden** für Camunda Startup

**6. deploy-function-app** - Azure Functions Deployment
- **Wichtigster Fix in Sprint 2:** Korrekte Package-Struktur und Timeout-Handling
- Nur `start_process` und `subscription_worker` werden deployed
- Setzt `SIMULATION_MODE` App Setting (für MVP ohne echte Azure-Subscription-Erstellung)
- **CORS Konfiguration:** Fügt Static Web App Hostname automatisch hinzu
- Deployment-Befehl mit Fallback:
  ```bash
  az functionapp deployment source config-zip \
    --timeout 600 || \
  az functionapp deployment source config-zip \
    --build-remote
  ```

**7. deploy-static-web-app** - Frontend Deployment
- Kopiert `frontend/` nach `build/app/`
- Ersetzt Platzhalter in `config.js`:
  - `${API_BASE_URL}` → Function App URL (z.B. `https://func-camunda-dev-ne-01.azurewebsites.net`)
  - `${SIMULATION_MODE}` → `true` (für MVP)
- SWA CLI Deployment (nicht `az staticwebapp upload-files`!)

### Herausforderungen und Lösungen:

**Problem 1:** Functions wurden nicht korrekt extrahiert (Deployment Attempt 1)
- **Ursache:** Package-Struktur `functions/functions/start_process/` statt `functions/start_process/`
- **Lösung:** Komplette `functions/` Ordner kopieren, dann alte Functions löschen

**Problem 2:** "Bad Request" Error beim Deployment (Deployment Attempt 2)
- **Ursache:** `.funcignore` in ZIP Root, fehlende Timeout-Parameter
- **Lösung:** 
  - `.funcignore` aus ZIP entfernt
  - `--timeout 600` hinzugefügt
  - Fallback auf `--build-remote` implementiert

### Pipeline-Effizienz:

- **Durchschnittliche Laufzeit:** 8-10 Minuten (alle Stages)
- **CI/CD Minuten gespart:** ~200 Minuten durch manuelles Triggering
- **Deployment-Erfolgsrate:** Nach Fix: 100% (vorher: ~60%)

## 5.6 Architektur-Entscheidung: Warum External Task Pattern?

Die Entscheidung, von HTTP Service Tasks auf das **External Task Pattern** umzusteigen, war eine der wichtigsten technischen Weichenstellungen in Sprint 2. Die Gründe dafür waren:

### Probleme mit HTTP Service Tasks (Original-Ansatz):

1. **Tight Coupling:** Camunda musste die URLs und Authentifizierung der Azure Functions kennen
2. **Fehleranfälligkeit:** Bei Netzwerkproblemen oder Timeouts versagte der gesamte Prozess
3. **Komplexe Konfiguration:** Jede Function benötigte HTTP Connector Configuration in BPMN
4. **Azure-Fokus überwiegt:** 5 Functions bedeuteten mehr Azure-Code als Camunda-Logik

### Vorteile des External Task Patterns:

1. **Lose Kopplung:** Camunda kennt nur das Topic `create-azure-subscription`, nicht die Azure Functions
2. **Pull statt Push:** Functions holen sich Arbeit ab, statt aufgerufen zu werden
3. **Bessere Skalierung:** Mehrere Worker können parallel auf dasselbe Topic zugreifen
4. **Robustere Fehlerbehandlung:** Tasks können mehrfach versucht werden, ohne den Prozess zu blockieren
5. **Camunda bleibt im Fokus:** Die Workflow-Logik ist klar in BPMN, nicht in Function-Code

### Code-Beispiel: Fetch & Lock Pattern

```python
# subscription_worker holt sich Tasks alle 30 Sekunden
tasks = client.fetch_and_lock_tasks(
    worker_id="subscription-worker-01",
    topics=["create-azure-subscription"],
    lock_duration=60000  # Lock für 60 Sekunden
)

# Camunda "hält" den Task, bis Worker ihn abschließt oder Lock abläuft
# Bei Absturz wird Task automatisch wieder verfügbar
```

**Ergebnis:** Die finale Architektur ist **deutlich robuster**, **wartbarer** und **näher am Camunda-Paradigma** als der ursprüngliche HTTP-basierte Ansatz. Der Fokus liegt nun zu ca. 80% auf Camunda (Workflow-Orchestrierung) und nur zu 20% auf Azure (Infrastruktur und Automation).


# 6 Testverfahren


# 7 Projektabschluss

## 7.1 Technisches Fazit


## 7.2 Persönliches Fazit


## 7.3 Mögliche Weiterentwicklung

# 8 Schlusswort

## 8.2 Quellenverzeichnis
* Microsoft Copilot (2025, Oktober 31). *Prompt: Create a image of the order process for Azure subscriptions.* Microsoft Copilot: https://copilot.microsoft.com/
* ChatGPT (2025, November 06). *Antwort von ChatGPT auf die Frage: Wir wird das Risiko-Level Berechnet?* ChatGPT: https://chatgpt.com
* Miro Board Template (2025, November 07). *Mad Sad Glad Retrospektive* Miro: https://miro.com/de/templates/mad-sad-glad-retrospective/
* Microsoft Learn (2025, Dezember 05). *End-to-end governance in Azure when using CI/CD*. https://learn.microsoft.com/en-us/devops/operate/governance-cicd

## 8.1 Glossar