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

## 5.1 Infrastructure as Code mit OpenTofu

Die gesamte Azure-Infrastruktur wird mit **OpenTofu** (Terraform) verwaltet und ist in zwei Hauptbereiche gegliedert:

### Bootstrap-Infrastruktur (`bootstrap/`)

Die Bootstrap-Umgebung wird **lokal von einem Admin-Account** deployed und dient als Basis für die CI/CD-Pipeline:

- **Service Principal:** Zentrale Identität für GitLab CI/CD mit Contributor-Rechten auf Management und Target Subscription
- **Storage Account:** Remote State Backend für OpenTofu mit Blob Container und State Locking
- **Key Vault:** Sichere Verwaltung von Secrets (Client Secret, DB Passwörter)

**Wichtig:** Der Bootstrap-Prozess wird nur einmal ausgeführt und ist **nicht Teil der CI/CD-Pipeline**, da er privilegierte Admin-Rechte erfordert.

### Haupt-Infrastruktur (`bin/`)

Die Haupt-Infrastruktur wird vollständig über **GitLab CI/CD** verwaltet:

- **Resource Group:** Container für alle Azure-Ressourcen
- **Virtual Network (VNet):** Privates Netzwerk mit 2 Subnets (ACI Subnet mit Delegation für Container Instance, Default Subnet für zukünftige Ressourcen)
- **Container Registry & Instance:** Hosting der Camunda Platform als Docker Container
- **PostgreSQL Flexible Server:** Persistente Datenbank für Camunda-Prozesse
- **Function App:** Azure Functions für Backend-Logik (Subscription-Erstellung, Approval-Tasks)
- **Static Web App:** Hosting des HTML/JavaScript-Frontends
- **Application Insights:** Monitoring und Logging aller Komponenten

**Modularisierung:** Die Infrastruktur ist in wiederverwendbare Terraform-Module strukturiert (`modules/container`, `modules/postgres`, etc.).

## 5.2 BPMN-Prozess mit Camunda

Der Subscription-Bestellprozess wurde in **Camunda Modeler** nach BPMN 2.0 Standard modelliert:

### Prozess-Key: `SubscriptionOrderProcess`

Der BPMN-Prozess ist als **Collaboration** mit zwei Pools aufgebaut:
1. **Customer Pool** - Repräsentiert den Endbenutzer (Fill out order form)
2. **Azure Subscription Process Pool** - Backend-Prozess mit zwei Lanes:
   - **System/Automation Lane:** Service Tasks für automatisierte Aktionen
   - **Cloud Services Team Lane:** User Tasks für manuelle Genehmigungen

**Kernelemente:**

**Service Tasks (mit `camunda:delegateExpression="dummyDelegate"`):**
- **Validate Input Data:** Prüfung der Formulardaten
- **Build Subscription Name:** Generierung des Subscription-Namens
- **Create Azure Subscription:** Aufruf der Azure Function zur Subscription-Erstellung
- **Send Validation Error / Rejection / Provisioning Error:** Fehler-Kommunikation zum Customer
- **Send Subscription Confirmation:** Success-Nachricht mit Subscription ID

**User Tasks:**
- **Fill out subscription order form** (Customer Pool) - Mit `camunda:formKey="embedded:deployment:index.html"`
- **Review of Subscription Request** (Cloud Services Team) - Manuelle Genehmigung

**Message Events mit expliziten `messageRef`-Attributen:**
- `Message_ValidationError` → Event_0nr1701
- `Message_Rejection` → Event_0mt0b1f
- `Message_ProvisioningError` → Event_189kaz5
- `Message_SubscriptionInfo` → Event_1hkaeep

**Gateways:**
- **Exclusive Gateway "Is the data valid?"** - Routing nach Validierung
- **Exclusive Gateway "Approved?"** - Routing nach Genehmigung

**Message Flows zwischen Pools:**
- Customer → Azure Process (Order Form Submission)
- Azure Process → Customer (Validation/Rejection/Error/Success Messages)

**Wichtig:** Die Service Tasks verwenden **Dummy Delegates** (`camunda:delegateExpression="dummyDelegate"`), da die eigentliche Logik in **Azure Functions** ausgelagert ist. Die Camunda-Engine dient primär als Workflow-Orchestrator.

## 5.3 Frontend-Entwicklung

Das Frontend ist als **Single-Page Application (SPA)** implementiert:

### Technologie-Stack:
- **HTML5:** Semantisches Markup mit Accessibility-Features
- **Tailwind CSS:** Utility-First CSS Framework (via CDN)
- **Vanilla JavaScript:** Keine zusätzlichen Frameworks

### Architektur:
```
frontend/
├── index.html       # Order Form mit Contoso corporate design
└── script.js        # Direkte Camunda REST API Integration
```

## 5.4 Azure Functions Backend

Das eigentliche Backend besteht aus **Python Azure Functions**, die von den Camunda Service Tasks aufgerufen werden:

### Function App Struktur:
```
app/
├── host.json
├── requirements.txt
└── functions/
    ├── create_subscription/     # Hauptfunktion: Azure Subscription erstellen
    ├── start_process/            # Camunda Process starten (alternative Entry Point)
    ├── approve_task/             # Camunda Task abschließen
    ├── get_pending_approvals/    # Offene Tasks abrufen
    └── shared/
        └── camunda_client.py     # Wiederverwendbare Camunda REST API Wrapper
```

## 5.5 GitLab CI/CD Pipeline

Die vollständige Deployment-Pipeline ist in `.gitlab-ci.yml` definiert mit **6 Stages**:

### Pipeline Architecture:

```
validate → plan → apply
                    ↓
           deploy-function-app
                    ↓
         build-static-web-app
                    ↓
        deploy-static-web-app
```

### Stage Details:

**1. validate** - OpenTofu Validation
- `tofu fmt -recursive` (Code Formatting)
- `tofu init` (Provider & Module Download)
- `tofu validate` (Syntax & Configuration Check)
- **Artifacts:** `.terraform/`, `.terraform.lock.hcl`

**2. plan** - Terraform Plan Generation
- `tofu plan -out=tfplan` (Execution Plan)
- `tofu show -no-color tfplan > plan.txt` (Human-readable Plan)
- **Artifacts:** `tfplan`, `plan.txt` (1 week retention)

**3. apply** - Infrastructure Deployment
- `tofu apply -auto-approve` (Nur auf `main` Branch)
- Generiert `.env` File mit Service Principal Credentials für Function App
- **Artifacts:** `app/.env` (1 day retention)

**4. deploy-function-app** - Azure Functions Deployment
- Installiert Azure Functions Core Tools 4
- Python Virtual Environment Setup + `pip install -r requirements.txt`
- Setzt `SIMULATION_MODE` App Setting (default: `true`)
- **CORS Konfiguration:** Fügt Static Web App Hostname zu Allowed Origins hinzu
- Erstellt `function-app.zip` Deployment Package
- Deployed via `az functionapp deployment source config-zip`

**5. build-static-web-app** - Frontend Build
- Kopiert `frontend/*` nach `build/app/`
- Ersetzt Platzhalter in `config.js`:
  - `${API_BASE_URL}` → Function App URL
  - `${SIMULATION_MODE}` → CI/CD Variable Wert
  - `${BUILD_DATE}` → Deployment Timestamp
- **Artifacts:** `build/app/` (1 day retention)

**6. deploy-static-web-app** - Static Web App Deployment
- **SWA CLI Deployment** (nicht `az staticwebapp upload-files`!)
- Fetches Deployment Token via `az staticwebapp secrets list`
- `swa deploy ${BUILD_OUTPUT_PATH} --deployment-token "${DEPLOYMENT_TOKEN}"`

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