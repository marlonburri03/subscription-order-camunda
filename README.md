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
    Start([Benutzer füllt Bestellformular aus]) --> Form[Bestellformular<br/>ausfüllen]
    Form --> WebApp[Frontend<br/>sendet Daten]
    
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

Dieser Abschnitt beschreibt die technische Umsetzung des automatisierten Subscription-Bestellprozesses. Die Lösung besteht aus mehreren zusammenspielenden Komponenten, die im Folgenden abschnitt detailliert erläutert werden. Dabei wird sowohl auf die Infrastruktur, die Prozessmodellierung als auch auf das Deployment eingegangen.

## 5.1 Infrastructure as Code mit OpenTofu/Terraform

Die gesamte Azure-Infrastruktur wurde als Code definiert und mit **OpenTofu** (Terraform-Fork) verwaltet. Dies ermöglicht eine reproduzierbare und automatisierte Bereitstellung aller benötigten Ressourcen in Azure. Der aktuelle stand der Deployten Resourcen ist in einem sogenanten Statefile abgelegt welches sich ebenfalls in Azure in einem Blob Storage befindet. Der Terraform Code wurde strategisch in zwei Bereiche unterteilt, welche unterschiedliche Lebenszyklen und Deployment-Strategien haben.

**Bootstrap:**
Der bootstrap-Ordner dient dazu, die grundlegenden Voraussetzungen für die weitere Entwicklung zu schaffen. Dabei werden vor allem ein Service Principal und die dafür notwendigen Berechtigungen bereitgestellt. Dieser Schritt wird bewusst nur einmal ausgeführt und muss lokal mit einem Account erfolgen, der über erhöhte Rechte verfügt. Der Hintergedanke ist, dass principle of least privilege sicherzustellen. Der Service Principal erhält ausschliesslich die Rechte, die er für seine Aufgaben tatsächlich benötigt. Dadurch wird verhindert, dass unnötige oder zu weitreichende Berechtigungen vergeben werden.

Ein weiterer wichtiger Aspekt ist, dass sich der Service Principal nicht selbst zusätzliche Rechte zuweisen kann. Dies schützt die Umgebung vor unbeabsichtigten oder unerwünschten privilege escalation und trägt massgeblich zur Sicherheit der Plattform bei. Zudem wird die Bootstrap-Infrastruktur klar von der späteren Anwendungs-Infrastruktur getrennt, was sowohl die Sicherheit als auch die Wartbarkeit erhöht. Der komplette Bootstrap-Prozess wird daher vorgängig mit einem privilegierten Konto, wie etwa einem Domain Administrator oder einem User Access Administrator, durchgeführt. Detaillierte Informationen zu diesem Ablauf befinden sich im Dokument `bootstrap/README.md`. Die Trennung des Bootstraps von der eigentlichen Infrastruktur ist bewusst gewählt. Da der Service Principal bereits existieren muss, bevor die CI/CD-Pipeline arbeiten kann, entsteht ein klassisches Chicken-Egg-Problem, das durch eine einmalige, manuelle Bootstrap-Phase gelöst wird. Nur privilegierte Konten führen diesen Schritt aus, wodurch sichergestellt wird, dass der Service Principal anschliessend mit minimalen erforderlichen Rechten arbeitet. Danach übernimmt ausschliesslich die Pipeline die Verwaltung der Infrastruktur.

**Hauptinfrastruktur**

Die **produktive Infrastruktur** (`bin/`) wird vollständig über **GitLab CI/CD** verwaltet. Das ausführen der Pipeline musste auf manuell umgestellt werden, da ich nicht wollte, dass es bei jedem Push die Pipeline startet, da ich nicht immer etwas deploybares hatte. Dafür wurde in der Pipeline gewisse Regeln eingeführt, welches das automatische ausführen der Pipeline unterbindet. Dies wird über eine in Gitlab gesetzte Variable `TRIGGER_PIPELINE` gesteuert. Wenn die auf true ist wird die Pipeline bei jedem durchlauf ausgeführt. Momentan ist sie auf false, da ich ja nicht möchte, dass sie bei jedem Push ausgeführt wird. Wenn die Pipeline startet werden folgende Schritte ausgeführt: `init` → `validate` → `plan` → `apply`. Dabei wird die Konfiguration syntaktisch geprüft und ein Ausführungsplan erzeugt. Die Authentifizierung erfolgt dabei über den im bootstrap erstellten Service Principal, dessen Zugangsdaten über die CI-Variablen gesetzt werden. Der erzeugte Plan wird anschliessend als Artefakt gespeichert, um im apply Stage den Plan anzuwenden und die gesamte Azure-Infrastruktur zu erstellt oder aktualisieren. Da OpenTofu deklarativ arbeitet, werden nur tatsächlich notwendige Änderungen vorgenommen. Nach erfolgreicher Anwendung werden wichtige Outputs wie z.B Container-Registry-Namen oder Service-URLs generiert und für weitere Stages bereitgestellt.


**Kern-Ressourcen und deren Zweck:**

| Ressource | Typ | Beschreibung | Modul |
|-----------|-----|-------------|-------|
| **Resource Group** | Container | Logischer Container für alle Ressourcen in Region NorthEurope | `resource_group` |
| **Virtual Network** | Netzwerk | Private Netzwerk-Range `10.20.7.0/24` mit 2 Subnets | `vnet` |
| **Container Registry** | Registry | Azure Container Registry für Docker Images | `container` |
| **Container Instance (camunda-container)** | Compute | Camunda Platform 7.23.0 mit 2 vCPU, 4 GB RAM | `container` |
| **PostgreSQL Server** | Datenbank | Flexible Server für Camunda Process Engine | `postgres` |
| **Container Instance (function-worker)** | Compute | Python 3.11 Runtime für 2 Functions | `function_app` |

Der Code wurde Modular aufgebaut und stellt dadurch sicher, dass der Code nicht redundant ist und Übersichtlich ist und fereinfacht die komplexität meiner Meinung nach. Ein weiterer entscheidender Vorteil besteht darin, dass alle relevanten Variablen, beispielsweise Umgebung, Region oder Verbindungsinformationen, zentral in der Datei `terraform.tfvars` gepflegt werden. Dadurch wird nicht nur eine klare Trennung von Konfiguration und Implementierungslogik erreicht, sondern auch eine flexible Wiederverwendbarkeit der Module ermöglicht. Sobald die Variablen angepasst werden, kann dieselbe modulare Infrastruktur theoretisch ohne weitere Anpassungen für mehrere Umgebungen wie z.B Development, Test oder Production ausgerollt werden. Der deklarative Terraform Code sorgt dafür, dass die Definitionen identisch bleiben und lediglich durch unterschiedliche Parameter neue, konsistente Umgebungen entstehen. 

Terraform liest den Remote State des Bootstrap-Projekts, um Service Principal Credentials und andere Admin-verwaltete Ressourcen-IDs zu referenzieren. Dies ermöglicht eine klare Trennung zwischen einmaliger Admin-Konfiguration (Bootstrap) und wiederholbarer CI/CD-Infrastruktur (bin/).

&nbsp;

## 5.2 Prozessmodellierung mit BPMN und Camunda

Der Subscription-Bestellprozess wurde nach **BPMN 2.0** Standard modelliert und folgt einem klaren, schlanken Design. Die finale Version nutzt das **External Task Pattern** für lose Kopplung zwischen Camunda und Azure Functions.

### 5.2.1 BPMN-Architektur und Design-Prinzipien

Der Prozess folgt dem **80/20-Prinzip:**
- **80% Camunda-Logik:** Prozess-Orchestrierung, Task-Management, Fehlerbehandlung
- **20% Azure-Integration:** Nur notwendige External Tasks

**Design-Evolution:**

| Version | Ansatz | Probleme | Lernpunkt |
|---------|--------|----------|-----------|
| v1-v3 | 5 HTTP Service Tasks | Enge Kopplung, BPMN-Update nötig | Zu Azure-zentriert |
| v4 | 3 Service Tasks + Fehlerbehandlung | Komplexe Retry-Logik | Zu viel Komplexität |
| v5 | **External Task Pattern** | ✅ Gelöst | **Finale Lösung** |

### 5.2.2 Prozess-Struktur (Final Version)

**Prozess-Key:** `SubscriptionOrderProcess` (Datei: `Subscription_Order_Process_Final.bpmn`)

**Ablauf:**

```
1. START - HTTP REST API Trigger
   └─ Prozessvariablen: subscriptionName, environment, responsible, etc.

2. USER TASK - Review Subscription Request
   ├─ Assignee: cloud-services-team
   ├─ Zeigt: subscriptionName, environment, responsible
   └─ Output: approved (true/false)

3. GATEWAY - Entscheidung
   ├─ approved == true  → zu External Task
   └─ approved != true  → zu End: Rejected

4. EXTERNAL TASK - Create Subscription (Topic)
   ├─ Topic: create-azure-subscription
   ├─ Worker: subscription_worker (Azure Function)
   └─ Outputs: subscriptionId, subscriptionStatus

5. END - Prozess abgeschlossen
```

### 5.2.3 Kernkomponenten im Detail

**1. Start Event - REST API Trigger**

Prozess wird direkt vom Frontend aufgerufen (kein Formular):

```bash
POST /engine-rest/process-definition/key/SubscriptionOrderProcess/start

{
  "variables": {
    "subscriptionName": {"value": "it-myproject-dev"},
    "projectName": {"value": "MyProject"},
    "environment": {"value": "dev"},
    "responsible": {"value": "John Doe"},
    "cost_center": {"value": "CC-123"}
  }
}
```

**2. User Task - Review Subscription Request**

```xml
<bpmn:userTask id="Task_ApproveSubscription" 
               name="Review Subscription Request">
  
  <!-- Zuweisung an Gruppe -->
  <bpmn:performer>
    <bpmn:resourceAssignmentExpression>
      <bpmn:formalExpression>cloud-services-team</bpmn:formalExpression>
    </bpmn:resourceAssignmentExpression>
  </bpmn:performer>
  
  <!-- Embedded Form -->
  <bpmn:extensionElements>
    <camunda:formData>
      <!-- Read-Only Kontextfelder -->
      <camunda:formField id="subscriptionName" 
                        label="Subscription Name" 
                        type="string">
        <camunda:properties>
          <camunda:property id="readonly" value="true" />
        </camunda:properties>
      </camunda:formField>
      
      <!-- Approval-Entscheidung -->
      <camunda:formField id="approved" 
                        label="Approve?" 
                        type="boolean" 
                        required="true" />
    </camunda:formData>
  </bpmn:extensionElements>
</bpmn:userTask>
```

**3. Exclusive Gateway - Routing**

```xml
<bpmn:exclusiveGateway id="Gateway_Decision" name="Approved?">
</bpmn:exclusiveGateway>

<bpmn:sequenceFlow id="Flow_Approved" 
                   sourceRef="Gateway_Decision" 
                   targetRef="Task_CreateSubscription">
  <bpmn:conditionExpression xsi:type="bpmn:tFormalExpression">
    ${approved == true}
  </bpmn:conditionExpression>
</bpmn:sequenceFlow>
```

**4. External Task - Subscription Creation**

```xml
<bpmn:serviceTask id="Task_CreateSubscription"
                  name="Create Azure Subscription"
                  camunda:type="external"
                  camunda:topic="create-azure-subscription">
</bpmn:serviceTask>
```

### 5.2.4 Deployment des BPMN-Prozesses

**Methode 1: Automatisch beim Container-Start**

Custom Camunda Docker Image enthält BPMN:

```dockerfile
FROM camunda/camunda-bpm-platform:7.23.0

COPY processes/Subscription_Order_Process_Final.bpmn \
     /camunda/configuration/resources/

COPY frontend/ /camunda/webapps/frontend/
```

**Methode 2: Runtime-Deployment via REST API**

```bash
curl -X POST \
  -F "deployment-name=Subscription Order v${CI_COMMIT_SHORT_SHA}" \
  -F "data=@processes/Subscription_Order_Process_Final.bpmn" \
  "http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest/deployment/create"
```

&nbsp;

## 5.3 External Task Worker: Standalone Python Application

Der External Task Worker wurde als **Standalone Python Application** implementiert, die als Azure Container Instance läuft. Die ursprüngliche Azure Functions Architektur wurde durch einen direkten Python-Worker ersetzt.

### 5.3.1 Architektur-Entscheidung: Von Azure Functions zu Standalone Worker

**❌ Ursprünglicher Ansatz (Azure Functions):**
- Azure Functions Runtime mit Timer Trigger
- Komplexe Deployment-Pipeline für Functions
- Overhead durch Functions Framework

**✅ Finaler Ansatz (Standalone Worker):**
- Direkte Python-Ausführung in Container
- Einfacheres Deployment (Docker Image)
- Volle Kontrolle über Worker-Logik
- Geringerer Resource-Footprint

**Projekt-Struktur:**

```
app/
├── function_app.py          ← Standalone Worker + HTTP Functions
├── requirements.txt         ← Python Dependencies
├── Dockerfile              ← Container Image Definition
└── host.json               ← (Legacy, nicht mehr verwendet)
```

**Dockerfile:**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 SIMULATION_MODE=true
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY function_app.py .
EXPOSE 7071
CMD [ "python", "function_app.py" ]
```

### 5.3.2 HTTP Function: start_process (CORS Proxy)

**Zweck:** Öffentlicher REST API Endpunkt für Frontend zum Starten eines Camunda-Prozesses

**Route:** `POST /api/start_process`

**Implementierung:**

```python
@app.function_name(name="start_process")
@app.route(route="start_process", methods=["POST"], auth_level=func.AuthLevel.FUNCTION)
def start_process(req: func.HttpRequest) -> func.HttpResponse:
    """Public endpoint for frontend to start Camunda process"""
    try:
        req_data = req.get_json()
        camunda_url = os.environ.get('CAMUNDA_URL')
        
        # Wrap variables in Camunda format
        camunda_variables = {
            "subscriptionName": {"value": req_data.get("subscriptionName")},
            "projectName": {"value": req_data.get("projectName")},
            "environment": {"value": req_data.get("environment")},
            "responsible": {"value": req_data.get("responsible")},
            "cost_center": {"value": req_data.get("cost_center")}
        }
        
        # Start process via Camunda REST API
        response = requests.post(
            f"{camunda_url}/process-definition/key/SubscriptionOrderProcess/start",
            json={"variables": camunda_variables},
            timeout=30
        )
        
        if response.ok:
            return func.HttpResponse(
                json.dumps({"success": True, "processInstanceId": response.json().get("id")}),
                status_code=200,
                mimetype="application/json"
            )
        else:
            return func.HttpResponse(
                json.dumps({"success": False, "error": "Camunda error"}),
                status_code=500,
                mimetype="application/json"
            )
    except Exception as e:
        return func.HttpResponse(
            json.dumps({"success": False, "error": str(e)}),
            status_code=500,
            mimetype="application/json"
        )
```

### 5.3.3 External Task Worker: Standalone Mode

**Zweck:** External Task Worker - Polls Camunda alle 5 Sekunden für "create-azure-subscription" Topic

**Mode:** Standalone (`if __name__ == "__main__": run_worker()`)

**Entry Point:**

```python
def run_worker():
  """Run the External Task Worker in standalone mode"""
  logger.info("Starting Camunda External Task Worker (Standalone Mode)")
  logger.info(f"Camunda URL: {CAMUNDA_URL}")
  logger.info(f"Topic: {TOPIC_NAME}")
  logger.info(f"Worker ID: {WORKER_ID}")
    
  worker = CamundaExternalTaskWorker(CAMUNDA_URL, WORKER_ID)
  poll_interval = 5  # Poll every 5 seconds
    
  try:
    while True:
      tasks = worker.fetch_and_lock(TOPIC_NAME, LOCK_DURATION)
            
      if tasks:
        logger.info(f"Fetched {len(tasks)} tasks")
        for task in tasks:
          process_subscription_task(task, worker)
            
      time.sleep(poll_interval)
  except KeyboardInterrupt:
    logger.info("Worker shutting down (Ctrl+C)")
```
**Task Processing mit E-Mail-Benachrichtigung:**

```python
for task in tasks:
  try:
    task_vars = task.get("variables", {})
        
    # Create subscription (simulation mode)
    if os.environ.get("SIMULATION_MODE", "false").lower() == "true":
      logger.info(f"SIMULATION MODE: Would create subscription {task_vars.get('subscriptionName')}")
      process_variables = {
        "subscriptionCreated": True,
        "subscriptionId": f"sub-{uuid.uuid4().hex[:8]}",
        "createdAt": datetime.now().isoformat()
      }
        
    # Complete task in Camunda
    worker.complete_task(task["id"], process_variables)
    logger.info(f"Successfully completed task {task['id']}")
        
    # Send email notification to requester
    requester_email = task_vars.get("responsibleEmail", {}).get("value")
    requester_name = task_vars.get("responsible", {}).get("value")
        
    if requester_email:
      mail_subject = f"Azure Subscription erstellt: {task_vars.get('subscriptionName', {}).get('value', '')}"
      mail_body = (
        f"Hallo {requester_name or ''},\n\n"
        f"Ihre Bestellung wurde erfolgreich verarbeitet.\n"
        f"Subscription-ID: {process_variables.get('subscriptionId')}\n"
        f"Erstellt am: {process_variables.get('createdAt')}\n\n"
        f"Freundliche Grüsse\nCamunda Automation"
      )
      send_email_notification(requester_email, mail_subject, mail_body)
  except Exception as task_error:
    logger.error(f"Error processing task {task['id']}: {task_error}")
    worker.fail_task(task["id"], str(task_error), retries=2)
```

**Implementierung mit Helper-Klasse:**
### 5.3.4 E-Mail-Benachrichtigung

Der Worker sendet automatisch E-Mails an Antragsteller nach erfolgreicher Subscription-Erstellung.

**SMTP-Konfiguration (Environment Variables):**

```bash
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=app-password-here
MAIL_FROM=noreply@yourcompany.com
```

**Implementierung:**

```python
def send_email_notification(to_email: str, subject: str, body: str) -> bool:
  """Send an email via SMTP using environment configuration."""
  try:
    smtp_host = os.environ.get("SMTP_HOST")
    smtp_port = int(os.environ.get("SMTP_PORT", "587"))
    smtp_user = os.environ.get("SMTP_USER")
    smtp_pass = os.environ.get("SMTP_PASS")
    mail_from = os.environ.get("MAIL_FROM", smtp_user)

    if not (smtp_host and smtp_user and smtp_pass and mail_from):
      logger.warning("SMTP not configured, skipping email notification")
      return False

    msg = EmailMessage()
    msg["From"] = mail_from
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(smtp_host, smtp_port) as server:
      server.starttls()
      server.login(smtp_user, smtp_pass)
      server.send_message(msg)

    logger.info(f"Notification email sent to {to_email}")
    return True
  except Exception as e:
    logger.error(f"Failed to send email: {e}")
    return False
```

**E-Mail-Inhalt:**

```
Von: noreply@yourcompany.com
An: requester@example.com
Betreff: Azure Subscription erstellt: test-subscription-001

Hallo Max Mustermann,

Ihre Bestellung wurde erfolgreich verarbeitet.
Subscription-ID: sub-abc12345
Erstellt am: 2025-12-12T14:30:00.123456

Freundliche Grüsse
Camunda Automation
```
### 5.3.5 CamundaExternalTaskWorker Helper-Klasse

**CamundaExternalTaskWorker Helper-Klasse:**

```python
class CamundaExternalTaskWorker:
    def __init__(self, base_url: str, worker_id: str):
        self.base_url = base_url.rstrip('/')
        self.worker_id = worker_id
        self.fetch_url = f"{self.base_url}/external-task/fetchAndLock"
    
    def fetch_and_lock(self, topic: str, lock_duration: int) -> list:
        """Fetch and lock external tasks from Camunda"""
        payload = {
            "workerId": self.worker_id,
            "maxTasks": 10,
            "usePriority": True,
            "topics": [{
                "topicName": topic,
                "lockDuration": lock_duration,
                "variables": ["subscriptionName", "workload", "responsible", "orgunit", "cost_center"]
                "variables": ["subscriptionName", "workload", "responsible", "responsibleEmail", "orgunit", "cost_center"]
            }]
        }
        
        response = requests.post(self.fetch_url, json=payload, timeout=10)
        return response.json() if response.ok else []
    
    def complete_task(self, task_id: str, variables: Dict):
        """Complete an external task"""
        url = f"{self.base_url}/external-task/{task_id}/complete"
        payload = {
            "workerId": self.worker_id,
            "variables": self._format_variables(variables)
        }
        
        requests.post(url, json=payload, timeout=10)
    
    def fail_task(self, task_id: str, error_message: str, retries: int = 3):
        """Report task failure with exponential backoff"""
        url = f"{self.base_url}/external-task/{task_id}/failure"
        
        base_timeout = 10000  # 10 seconds
        retry_timeout = base_timeout * (2 ** (3 - retries)) if retries > 0 else base_timeout
        
        payload = {
            "workerId": self.worker_id,
            "errorMessage": error_message,
            "retries": retries,
            "retryTimeout": int(retry_timeout)
        }
        
        requests.post(url, json=payload, timeout=10)
    
    def _format_variables(self, variables: Dict) -> Dict:
      """Format variables for Camunda with correct type detection"""
      formatted = {}
      for key, value in variables.items():
        # CRITICAL: bool is subclass of int in Python; check bool FIRST
        if isinstance(value, bool):
          var_type = "Boolean"
        elif isinstance(value, int):
          var_type = "Integer"
        elif isinstance(value, str):
          var_type = "String"
        else:
          var_type = "String"
        formatted[key] = {
          "value": value,
          "type": var_type
        }
      return formatted
### 5.3.6 Deployment als Azure Container Instance

Der Worker wird als Docker Container in Azure Container Instance deployed:

```bash
az container create \
  --name function-worker \
  --resource-group rg-camunda-dev-ne-01 \
  --image acrcamundadev01.azurecr.io/function-worker:latest \
  --cpu 1 \
  --memory 1 \
  --environment-variables \
    SIMULATION_MODE=true \
    CAMUNDA_URL=http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest \
    SMTP_HOST=smtp.gmail.com \
    SMTP_PORT=587 \
    SMTP_USER=your-email@gmail.com \
    SMTP_PASS=app-password \
    MAIL_FROM=your-email@gmail.com \
  --restart-policy Always
```

**Container-Eigenschaften:**
- **Name:** `function-worker` (fest, wird bei jedem Deployment überschrieben)
- **Image:** `acrcamundadev01.azurecr.io/function-worker:latest`
- **Poll-Intervall:** 5 Sekunden
- **Lock-Duration:** 60 Sekunden
- **Restart-Policy:** Always (automatischer Neustart bei Absturz)

**SIMULATION_MODE:**
```

**SIMULATION_MODE:**

- ✅ **SIMULATION_MODE=true** (aktuell): Erstellt Fake-Subscription-IDs, keine echten Azure API-Calls
- ❌ **SIMULATION_MODE=false** (Produktion): Erstellt echte Azure Subscriptions via Management API

&nbsp;

## 5.4 Deployment-Pipeline mit GitLab CI/CD

Die gesamte Lösung wird über eine **automatisierte CI/CD Pipeline** deployed. Diese ist in `.gitlab-ci.yml` definiert und wird bei jedem Push auf `main` automatisch ausgeführt.

### 5.4.1 Pipeline-Architektur und Stages

```
┌─────────────────────────────────────────┐
│         GitLab CI/CD Pipeline           │
├─────────────────────────────────────────┤
│ Stage 1: VALIDATE                       │
│ ├─ Terraform Validate                  │
│ └─ JSON Lint                            │
│                                         │
│ Stage 2: PLAN                           │
│ ├─ Terraform Plan                      │
│ └─ Artifact: tfplan                    │
│                                         │
│ Stage 3: APPLY (Infrastruktur)         │
│ ├─ Terraform Apply                     │
│ └─ Outputs speichern                   │
│                                         │
│ Stage 4: BUILD-CONTAINER               │
│ ├─ Docker build (Camunda)              │
│ ├─ Docker push zu ACR                  │
│ └─ Container restart                   │
│                                         │
│ Stage 5: DEPLOY-BPMN                   │
│ ├─ BPMN via REST API                   │
│ └─ Version mit Commit-Hash             │
│                                         │
│ Stage 6: DEPLOY-FUNCTION               │
│ ├─ Docker build (function-worker)      │
│ ├─ Push zu ACR                         │
│ └─ Azure Container Instance starten    │
│                                         │
│ Stage 7: HEALTH-CHECK                  │
│ ├─ HTTP Health Checks                  │
│ └─ Gesamtstatus überprüfen             │
└─────────────────────────────────────────┘
```

### 5.4.2 Kritische Stages im Detail

**Stage 3: APPLY - Infrastruktur Deployment**

```yaml
apply:
  stage: apply
  image: opentofu-cli:latest
  script:
  - cd ${TF_ROOT}
  - tofu init -upgrade
  - tofu apply -auto-approve -no-color
  - tofu output -json > outputs.json
  artifacts:
    paths:
    - ${TF_ROOT}/outputs.json
  only:
  - main
```

**Stage 4: BUILD-CONTAINER - Camunda Image**

```yaml
build-and-push-container:
  stage: build-container
  image: ubuntu:22.04
  services:
  - docker:dind
  script:
  - export ACR_LOGIN_SERVER=$(jq -r '.acr_login_server.value' bin/outputs.json)
  - docker build -t ${ACR_LOGIN_SERVER}/camunda-platform:latest .
  - az acr login --name $(echo $ACR_LOGIN_SERVER | cut -d. -f1)
  - docker push ${ACR_LOGIN_SERVER}/camunda-platform:latest
  - az container restart --name aci-camunda-dev-ne-01 \
      --resource-group rg-camunda-dev-ne-01
  needs:
  - apply
  dependencies:
  - apply
```

**Stage 6: DEPLOY-FUNCTION - Function Worker**

```yaml
deploy-function-app:
  stage: deploy-function
  script:
  # Build and push Docker image
  - docker build -t ${ACR_LOGIN_SERVER}/function-worker:latest app/
  - docker push ${ACR_LOGIN_SERVER}/function-worker:latest
  
  # Delete old container if exists (fixed name strategy)
  - |
    EXISTING=$(az container list --query "[?name=='function-worker'].name" -o tsv)
    if [ -n "$EXISTING" ]; then
      az container delete --name function-worker --yes
    fi
  
  # Create new container with SMTP variables
  - |
    az container create \
      --name "function-worker" \
      --image ${ACR_LOGIN_SERVER}/function-worker:latest \
      --environment-variables \
        SIMULATION_MODE=${SIMULATION_MODE:-true} \
        SMTP_HOST=${SMTP_HOST} \
        SMTP_PORT=${SMTP_PORT:-587} \
        SMTP_USER=${SMTP_USER} \
        SMTP_PASS=${SMTP_PASS} \
        MAIL_FROM=${MAIL_FROM} \
      --restart-policy Always
```

**Änderungen:**
- ✅ Fester Container-Name `function-worker`
- ✅ Alte Container werden gelöscht
- ✅ SMTP-Umgebungsvariablen

### 5.4.3 Trigger und CI/CD Variables

**Automatischer Trigger:**

```yaml
workflow:
  rules:
  - if: '$CI_PIPELINE_SOURCE == "web"'
    when: always
  - if: '$CI_COMMIT_BRANCH == "main" && $TRIGGER_PIPELINE == "true"'
    when: always
  - when: never
```

**CI/CD Variables (in GitLab UI konfigurieren):**

**Pflicht (Azure):**
```
AZURE_CLIENT_ID         = [Service Principal App ID]
AZURE_CLIENT_SECRET     = [Secret]  (MASKED)
AZURE_TENANT_ID         = 00000000-0000-0000-0000-000000000011
```

**E-Mail-Benachrichtigungen (Empfohlen):**
```
SMTP_HOST               = smtp.gmail.com
SMTP_PORT               = 587
SMTP_USER               = your-email@gmail.com
SMTP_PASS               = [Gmail App Password]  (MASKED)
MAIL_FROM               = noreply@yourcompany.com
```

**Optional:**
```
SIMULATION_MODE         = true  (default)
TRIGGER_PIPELINE        = true
```

Siehe `PIPELINE.md` und `EMAIL_SETUP.md` für Details.

&nbsp;


## 5.5 Health Checks und Monitoring

Die Azure Functions bieten Health Check Endpoints für Monitoring und Liveness Probes.

**Health Check Endpoint:** `GET /api/health`

```python
@app.function_name(name="Health")
@app.route(route="health", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    """Health check endpoint for liveness probe"""
    try:
        # Check Camunda connectivity
        camunda_url = os.environ.get('CAMUNDA_URL')
        camunda_healthy = False
        
        if camunda_url:
            health_url = f"{camunda_url}/engine/default/metrics"
            response = requests.get(health_url, timeout=5)
            camunda_healthy = response.status_code == 200
        
        health_data = {
            "status": "healthy" if camunda_healthy else "degraded",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
            "checks": {
                "camunda": "healthy" if camunda_healthy else "unhealthy",
                "function": "healthy",
                "simulation_mode": os.environ.get("SIMULATION_MODE", "false").lower() == "true"
            }
        }
        
        status_code = 200 if camunda_healthy else 503
        
        return func.HttpResponse(
            json.dumps(health_data),
            status_code=status_code,
            mimetype="application/json"
        )
    except Exception as e:
        return func.HttpResponse(
            json.dumps({"status": "unhealthy", "error": str(e)}),
            status_code=503,
            mimetype="application/json"
        )
```

**Response Beispiel:**

```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T14:30:00.000Z",
  "version": "1.0.0",
  "checks": {
    "camunda": "healthy",
    "function": "healthy",
    "simulation_mode": true
  }
}
```

&nbsp;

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

# Camunda "hält" den Task, bis Worker ihn abschliesst oder Lock abläuft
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
* Microsoft Learn (2025, Dezember 12). *Terraform Service Principal Authentication*. https://learn.microsoft.com/en-us/azure/developer/terraform/authenticate-to-azure
* Microsoft Learn (2025, Dezember 12). *Azure RBAC Best Practices*. https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices

## 8.1 Glossar