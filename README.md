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
    Start([Benutzer füllt Bestellformular aus]) --> Form["Frontend<br/>(im Camunda Container)<br/>ausfüllen"]
    Form --> WebApp["POST /api/start_process<br/>an Worker"]
    
    WebApp --> Worker1["🐍 Worker Container<br/>validiert Eingaben"]
    Worker1 --> StartCamunda["startet Camunda Prozess<br/>über REST API"]
    StartCamunda --> Camunda["🔄 Camunda Engine<br/>orchestriert Workflow"]
    
    Camunda --> AutoValidate["📋 Auto Validierung<br/>in Camunda"]
    AutoValidate --> ValidResult{Daten<br/>gültig?}
    ValidResult -->|Nein| Error1["❌ Validierungsfehler<br/>zurück zum Worker"]
    ValidResult -->|Ja| Approval["👤 User Task:<br/>Approval durch Cloud-Team"]
    
    Approval --> ApprovalResult{Genehmigt?}
    ApprovalResult -->|Ablehnung| Error2["❌ Bestellung<br/>abgelehnt"]
    ApprovalResult -->|Genehmigung| ExtTask["⚙️ External Task:<br/>Topic: create-azure-subscription"]
    
    ExtTask --> Polling["🔁 Worker pollt<br/>fetchAndLock ~5s"]
    Polling --> HasTask{Task<br/>vorhanden?}
    HasTask -->|Ja| SimCheck{SIMULATION_<br/>MODE?}
    HasTask -->|Nein| Polling
    
    SimCheck -->|true| FakeSub["✅ Fake Subscription-ID<br/>(Simulation)"]
    SimCheck -->|false| AzureAPI["☁️ Azure API<br/>erstellt Subscription"]
    FakeSub --> Complete["✔️ completeTask<br/>an Camunda"]
    AzureAPI --> Complete
    
    Complete --> Camunda
    Camunda --> Success["✅ Prozess<br/>abgeschlossen"]
    Success --> EmailOpt["📧 Optional:<br/>Email Bestätigung"]
    
    Error1 --> Worker1
    Error2 --> EmailOpt
    EmailOpt --> End([Bestellung<br/>verarbeitet])

    style Start fill:#e1f5ff
    style Form fill:#e3f2fd
    style Worker1 fill:#f3e5f5
    style Camunda fill:#e8f5e9
    style Success fill:#d4edda
    style Error1 fill:#f8d7da
    style Error2 fill:#f8d7da
    style Approval fill:#fff3cd
    style End fill:#d4edda
    style Polling fill:#f3e5f5
```

*Vereinfachter Ablauf des Azure Subscription Bestellprozesses.*

Der Ablauf lässt sich in folgende Phasen unterteilen:

1. **Bestellung erfassen:** Der Benutzer füllt das Bestellformular im Frontend aus, das direkt im Camunda-Container (Tomcat) gehostet wird, und sendet die Anfrage ab. Das Formular validiert die Eingaben clientseitig, bevor die Daten an den Worker-Container übermittelt werden.

2. **Prozess starten:** Der Worker Container empfängt die Bestelldaten über den Endpunkt `/api/start_process`, führt eine serverseitige Validierung durch und startet einen neuen Camunda-Prozess über die REST API. Dabei werden alle relevanten Bestellinformationen als Prozessvariablen übergeben.

3. **Workflow-Ausführung:** Der Camunda-Prozess durchläuft mehrere Tasks: Zunächst erfolgt eine automatische Eingabevalidierung innerhalb der Engine, gefolgt von einem manuellen Genehmigungsschritt (User Task), den das Cloud-Team durchführt. Nach erfolgter Genehmigung wird ein External Task mit dem Topic `create-azure-subscription` zur Verfügung gestellt.

4. **External Task Worker:** Der Worker-Container führt kontinuierlich ein Polling durch und fragt alle ~5 Sekunden bei Camunda nach, ob neue External Tasks anstehen. Sobald der Task verfügbar ist, sperrt der Worker ihn für 60 Sekunden und verarbeitet die Subscription-Erstellung. Je nach Konfiguration (`SIMULATION_MODE`) wird entweder eine Fake-ID generiert oder die echte Azure API aufgerufen.

5. **Subscription erstellen:** Der Worker authentifiziert sich über die Managed Identity gegenüber Azure und sendet die Anfrage zur Subscription-Erstellung. Nach erfolgreicher Erstellung (oder Simulation) übermittelt der Worker das Ergebnis (Subscription-ID, Timestamp) zurück an Camunda.

6. **Abschluss:** Camunda schließt den Prozess ab. Der Worker sendet optional eine E-Mail-Bestätigung an den Antragsteller, falls eine `responsibleEmail` vorhanden ist. Das Frontend kann den Prozessstatus jederzeit über die Prozess-ID abfragen.

Diese Architektur ermöglicht eine vollständige Entkopplung zwischen dem Bestellformular und der Prozesslogik. Der Worker kann unabhängig versioniert und deployed werden, während das BPMN-Modell stabil bleibt. Die Verwendung von External Tasks macht das System hochgradig flexibel und ermöglicht es, verschiedene Implementierungslogiken (Simulation vs. Real, unterschiedliche Azure APIs) auszutauschen, ohne das Workflow-Modell zu ändern.

4. **Subscription erstellen:** Ein HTTP Service Task in Camunda ruft die Azure Function `create_subscription` auf. Diese Function authentifiziert sich über eine Managed Identity gegenüber Azure und sendet einen PUT-Request an die Azure Management API (Subscription Alias API). Die API startet den Provisionierungsprozess und gibt sofort einen 202 Accepted Status zurück.

5. **Status überwachen:** Die `create_subscription` Function führt ein Polling durch, um den Provisionierungsstatus zu überwachen. Sobald die Subscription erfolgreich erstellt wurde (Status: Provisioned), werden die Subscription-ID und weitere Details zurück an Camunda übergeben.

6. **Abschluss:** Nach erfolgreicher Erstellung wird der Prozess abgeschlossen und die Bestätigung über die gesamte Aufrufkette zurück an den Benutzer übermittelt. Das Frontend zeigt eine Erfolgsmeldung mit der Process Instance ID an, über die der Benutzer den Status der Bestellung jederzeit nachverfolgen kann.

Diese Architektur ermöglicht eine vollständige Entkopplung der einzelnen Komponenten und stellt sicher, dass jeder Schritt nachvollziehbar protokolliert wird. Die Verwendung von Managed Identities eliminiert die Notwendigkeit, Secrets manuell zu verwalten, und erhöht somit die Sicherheit der gesamten Lösung.

&nbsp;

# 5 Umsetzung

Dieser Abschnitt beschreibt die technische Umsetzung des automatisierten Subscription-Bestellprozesses. Die Lösung besteht aus mehreren zusammenspielenden Komponenten, die im Folgenden abschnitt detailliert erläutert werden. Dabei wird sowohl auf die Infrastruktur, die Prozessmodellierung als auch auf das Deployment eingegangen.

## 5.1 Infrastructure as Code mit Terraform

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

## 5.2 Camunda Docker Container

Der Camunda Docker Container bildet das zentrale Element des Subscription-Bestellsystems. In ihm läuft die Camunda Platform 7.23.0 auf Basis von Tomcat. Der Container ist für die vollständige Orchestrierung der BPMN-Prozesse verantwortlich, stellt die REST-API für externe Komponenten bereit und hostet gleichzeitig das Frontend, über das Bestellungen erfasst werden.

Seine Hauptaufgabe ist es, Prozesse auszuführen und deren Zustand zu verwalten. Darüber hinaus stellt Camunda die notwendigen HTTP-Endpunkte bereit, um Prozesse zu starten, Tasks zu bearbeiten und External Tasks durch Worker abholen zu lassen. Zusätzlich wird das HTML/JavaScript-Frontend direkt im Container ausgeliefert, sodass das Bestellformular ohne zusätzliche Web-Infrastruktur erreichbar ist. Sowohl manuelle User Tasks (z. B. Genehmigungen) als auch technische External Tasks werden zentral durch die Engine verwaltet.

**Container-Setup:**

Im Ordner `docker/` befinden sich alle Dateien, die für den Build und die Initialisierung des Camunda-Containers notwendig sind.

Das Dockerfile erweitert das offizielle Camunda-Base-Image (camunda/camunda-bpm-platform:tomcat-7.23.0) zu einem projektspezifischen Custom Image. Beim Build werden die BPMN-Prozessdefinitionen in ein temporäres, beschreibbares Verzeichnis kopiert, damit sie später automatisiert deployed werden können. Zusätzlich wird das Frontend unter /camunda/webapps/frontend bereitgestellt, sodass es direkt über den Camunda-Tomcat ausgeliefert wird. Um Browser-Zugriffe vom Frontend auf die Camunda-REST-API zu ermöglichen, wird eine CORS-Konfiguration eingebunden. Ein Startup-Script wird integriert und ausführbar gemacht, Berechtigungen werden korrekt gesetzt, und beim Container-Start wird Camunda als Hauptprozess gestartet, während das Deployment-Script parallel ausgeführt wird.

Das Script `camunda-startup.sh` sorgt dafür, dass beim Start des Containers automatisch die aktuellen BPMN-Prozesse deployed werden. Es wartet zunächst darauf, dass die Camunda-REST-API erreichbar ist, und prüft dies über einen einfachen Readiness-Check. Sobald die Engine verfügbar ist, werden alle BPMN-Dateien aus dem temporären Verzeichnis über die REST-API deployed. Dabei wird bewusst die Option verwendet, nur geänderte Prozesse neu zu deployen. Selbst wenn das Deployment fehlschlägt läuft der Container stabil weiter. Umfangreiche Log-Ausgaben machen den Ablauf transparent und nachvollziehbar.

Die Datei `camunda-cors-fragment.xml` ergänzt die Tomcat-Konfiguration um einen CORS-Filter. Dadurch sind Browser-Requests vom Frontend zur Camunda-REST-API erlaubt. In der aktuellen Konfiguration werden alle Origins zugelassen, was für Entwicklungs- und Testumgebungen praktisch ist. Für einen produktiven Betrieb sollte dies jedoch auf explizite Domains eingeschränkt werden. Ohne diese Konfiguration würden moderne Browser die REST-Aufrufe blockieren.

**Terraform Container-Modul:**

Die Azure-seitige Bereitstellung des Camunda-Containers erfolgt über das Terraform-Modul `bin/modules/container`. Dieses Modul erstellt die gesamte Infrastruktur, die für den Betrieb notwendig ist.

Es definiert eine Azure Container Registry, in der die Custom Camunda Images abgelegt werden. Diese Registry dient als zentrale Quelle für die CI/CD-Pipeline und ermöglicht einen kontrollierten Image-Pull durch die Laufzeitumgebung. Zusätzlich wird eine Azure Container Instance erstellt, in der der Camunda-Container ausgeführt wird. CPU-, Speicher- und Port-Konfiguration und Netzwerkanbindung sind klar definiert.

Besonders wichtig ist die Verwendung einer User-Assigned Managed Identity, über die der Container sicher mit anderen Azure-Ressourcen interagieren kann, ohne Zugangsdaten im Image zu hinterlegen. Die Verbindung zur externen PostgreSQL-Datenbank wird über Umgebungsvariablen hergestellt, die beim Start des Containers injiziert werden.

Durch diese klare Trennung zwischen Container-Image, Startup-Logik und Infrastruktur-Definition bleibt das System gut wartbar und erweiterbar. Änderungen am Prozess oder Frontend erfordern lediglich ein neues Image, während die Infrastruktur stabil über Terraform verwaltet wird.


## 5.3 Prozessmodellierung mit BPMN und Camunda

Der Bestellprozess wurde nach dem BPMN 2.0 standart modelliert und nuzt das External Task Pattern um den Prozess von der technischen Ausführung zu trennen. Ziel ist es ein stabiles und verständliches Prozessmodell zu haben das sich nur selten ändert, während die technische logik im Worker-Container weiterentwickelt und unabhängig deployt werden kann. Der BPMN Prozess wurde schrittweise aufgebaut und entsprechend deployed. Fokus lag dabei darauf, dass der Prozess schlussendlich funktioniert. Ich habe bemerkt, dass der zuvor Modellierte Prozess welcher ich im letzten Sprint gemacht habe nicht ganz so realistisch war und vorallem für den Bestellprozess nicht ganz passend. 

**External Task:**

Im Prozessmodell ist der Service Task `Create Azure Subscription` als External Task mit dem Topic `create-azure-subscription` definiert. Sobald der Task im Prozess erreicht wird, legt Camunda dafür einen offenen External Task an. Die Python Function im worker-container prüft alle 5 Sekunden mit fetchAndLock ob ein Task mit dem Topic `create-azure-subscription` ansteht. Damit bemerkt der Worker neue Aufgaben nicht per Push, sondern durch zyklisches Polling. Camunda liefert nur Tasks, die gerade anstehen und zum Topic passen. Wenn ein Task mit dem entsprechenden Topic reinkommt extrahiert der Input Validator Abschnitt in der Python Function die notwendigen Prozess-Variablen wie z.B `subscriptionName`, `responsible`, `orgunit` usw. Da ich meinem Service Principal in Azure nicht die notwendigen Berechtigungen geben kann, damit er die Azure Subscriptions erstellen kann, wurde die Function in einen Simulation Mode versetzt. Dadurch wird die erstellung einer Subscription Simuliert ohne effektiv eine zu erstellen. Zurück kommt eine fake Subscription-ID und quittiert den Task als erfolgreich completed und übergibt die Ergebnisvariablen (ID, Timestamp und responsibleEmail) um die Bestätigung an die antragstellende Person zu verschicken. Im Realmodul, wenn der Service Principal die notwendigen Berechtigungen hat, muss die Function mit einem Azure-Call erweitert werden. Bei fehlern gibt der External Task den status fail mit Retries und Backoff zurück, damit Camunda den Task später erneut versuchen kann.

**Eckpunkte**
- Prozess-Key: `SubscriptionOrderProcess` (BPMN-Datei: [processes/Subscription_Order_Process_Final.bpmn](processes/Subscription_Order_Process_Final.bpmn)).
- Externer Task: Topic `create-azure-subscription`, verarbeitet vom Standalone Python-Worker (Azure Container Instance), Poll-Intervall ~5 s, Lock-Duration 60 s.
- Bestellformular: Das im Camunda-Container (Tomcat) gehostete Frontend sammelt die Formulardaten und ruft den HTTP-Endpunkt `POST /api/start_process` des Workers auf. Der Worker validiert die Eingaben serverseitig und startet den Camunda-Prozess über die REST API (`/process-definition/key/SubscriptionOrderProcess/start`).
- User Task (Approval): Manueller Task in Camunda, der vom Cloud-Team bearbeitet wird. Erst nach Genehmigung wird der External Task zur Subscription-Erstellung ausgeführt.
- Ergebnisvariablen: `subscriptionCreated` (Boolean), `subscriptionId`, `createdAt`; E-Mail-Bestätigung an die antragstellende Person (sofern `responsibleEmail` vorhanden).



## 5.4 External Task Worker: Standalone Python Application

Der External Task Worker läuft als eigenständige Container Instance in Azure und bildet das technische Rückgrat der Prozessausführung. Er wird bewusst getrennt vom Camunda Container betrieben, um eine klare Entkopplung zu erreichen. Camunda übernimmt ausschliesslich die Modellierung und Orchestrierung des Prozesses, während der Worker die eigentliche Business- und Integrationslogik ausführt. Dadurch kann der Worker unabhängig versioniert, getestet und deployt werden, ohne dass am BPMN-Modell laufend Anpassungen nötig sind.

Der Worker erfüllt dabei zwei zentrale Aufgaben. Zum einen stellt er einen REST-Endpunkt (`/api/start_process`) bereit, über den die Daten aus dem Bestellformular entgegengenommen werden. Diese Eingaben werden serverseitig validiert und anschliessend genutzt, um den BPMN-Prozess in Camunda zu starten. Zum anderen läuft im Worker ein permanenter Polling-Loop, der etwa alle fünf Sekunden über `fetchAndLock` nach offenen External Tasks mit dem Topic `create-azure-subscription` sucht, diese für 60 Sekunden sperrt und verarbeitet.

Über die Umgebungsvariable SIMULATION_MODE lässt sich steuern, ob der Worker reale Azure-API-Aufrufe ausführt oder lediglich simulierte Subscription-IDs zurückliefert. Die erzeugten Ergebnisvariablen sowie optionale E-Mail-Benachrichtigungen werden anschliessend an Camunda beziehungsweise an die antragstellende Person zurückgegeben.

Die gesamte Konfiguration des Workers erfolgt ausschliesslich über Environment-Variablen wie CAMUNDA_URL, WORKER_ID, TOPIC_NAME, LOCK_DURATION, SMTP_* oder SIMULATION_MODE. Diese werden im CI/CD-Prozess in das Image beziehungsweise direkt in die Container Instance injiziert. Dadurch bleibt das BPMN-Modell stabil, während funktionale Änderungen hauptsächlich im Worker-Code umgesetzt werden.

Im Ordner app/ ist das Zusammenspiel der Komponenten klar strukturiert. Das Dockerfile baut das Worker-Image, installiert über requirements.txt die benötigten Python-Abhängigkeiten und kopiert function_app.py als zentrales Skript. In dieser Datei befinden sich sowohl der HTTP-Endpunkt zum Starten des Prozesses als auch die Polling-Logik inklusive der Hilfsklasse CamundaExternalTaskWorker.

Der Container selbst wird bewusst nicht dauerhaft über Terraform verwaltet. Stattdessen wird er bei jedem Build oder Release neu aus dem aktuellen Image durch die Pipeline bereitgestellt. So bleibt der langfristige Infrastruktur-State (z. B. Netzwerk, DNS, Container Registry) in Terraform abgebildet, während das kurzlebige und häufig wechselnde Worker-Deployment gezielt über CI/CD gesteuert wird.

```mermaid
flowchart LR
  A["Frontend (Tomcat)"] --> B["POST /api/start_process/"]
  B --> C["Camunda Engine"]
  C --> D{"User Task<br/>Approval"}
  D -->|Approved| E["External Task<br/>Topic: create-azure-subscription"]
  D -->|Rejected| L["Ende mit Ablehnung"]

  E --> F["Worker fetchAndLock<br/>poll: ~5s, lock: 60s"]
  F --> G{"SIMULATION_MODE?"}
  G -->|true| H["Fake subscriptionId<br/>set result vars"]
  G -->|false| I["Azure API call<br/>(geplant)"]
  H --> J["completeTask - Camunda"]
  I --> J
  J --> K["Email an Antragsteller<br/>falls responsibleEmail"]

  style D fill:#fff3cd
  style E fill:#e8f0fe
  style F fill:#e8f0fe
```

### 5.4.1 HTTP-Endpoint: start_process

Dieser Endpunkt empfängt die Bestelldaten vom Frontend und leitet sie an Camunda weiter. Wenn ein Benutzer das Formular abschickt, landen die Daten hier. Die Funktion prüft zunächst, ob alle Pflichtfelder ausgefüllt und korrekt formatiert sind (z. B. gültige E-Mail-Adresse). Anschliessend werden die Daten in das Camunda-Format umgewandelt und der Prozess wird gestartet. Besonderheiten: Die Funktion merkt sich bereits verarbeitete Anfragen (Idempotenz), damit versehentliche Doppelklicks nicht zu mehreren Bestellungen führen. Bei Netzwerkproblemen wird der Aufruf automatisch wiederholt (Retry-Logik). Das Frontend erhält als Antwort eine Prozess-ID, mit der der Status der Bestellung später abgefragt werden kann.

### 5.4.2 Timer-Funktion: subscription_worker

Diese Funktion läuft automatisch alle 30 Sekunden und fragt bei Camunda nach, ob es neue Aufgaben gibt. Wenn der Prozess bei einem External Task angekommen ist (Topic: `create-azure-subscription`), holt sich der Worker diese Aufgabe, sperrt sie für 60 Sekunden und beginnt mit der Verarbeitung. Die Funktion extrahiert alle relevanten Daten aus dem Prozess (Name, Verantwortlicher, Kostenstelle usw.) und ruft die Subscription-Erstellung auf. Nach erfolgreicher Erstellung meldet sie das Ergebnis zurück an Camunda, sodass der Prozess weiterlaufen kann. Bei Fehlern wird die Aufgabe mit Retry-Information markiert, damit Camunda sie später erneut versuchen kann.

### 5.4.3 Health-Check-Endpunkt

Dieser einfache Endpunkt dient zur Überwachung der Worker-Gesundheit. Er prüft, ob die Anwendung läuft und ob eine Verbindung zu Camunda besteht. Das ist wichtig für automatisierte Monitoring-Systeme und die Azure Container Instance, die darüber erkennt, ob der Worker noch funktioniert. Die Antwort enthält den Status (healthy/unhealthy), einen Zeitstempel und Details zu einzelnen Komponenten. Wenn Camunda nicht erreichbar ist, wird der Status auf "degraded" gesetzt, damit Betriebsteams frühzeitig gewarnt werden.

### 5.4.4 Prozess-Status-Abfrage

Über diesen Endpunkt kann das Frontend (oder ein anderes System) den aktuellen Stand einer Bestellung abfragen. Die Funktion benötigt nur die Prozess-ID, die beim Start zurückgegeben wurde, und fragt dann bei Camunda nach dem aktuellen Status. Die Antwort zeigt, ob der Prozess noch läuft, bereits abgeschlossen ist oder wann er beendet wurde. Das ermöglicht es Benutzern, den Fortschritt ihrer Bestellung nachzuverfolgen, ohne dass sie direkt in Camunda schauen müssen.

### 5.4.5 Eingabe-Validierung (Input Validator)

Der Input Validator prüft alle eingehenden Bestelldaten auf Vollständigkeit und Korrektheit, bevor sie weiterverarbeitet werden. Er kontrolliert, ob alle Pflichtfelder ausgefüllt sind, ob die E-Mail-Adresse ein gültiges Format hat, ob der gewählte Subscription-Typ erlaubt ist und ob die angegebenen Umgebungen (dev, test, production) gültig sind. Zusätzlich wird geprüft, ob die Bedingungen akzeptiert wurden und ob Längenbeschränkungen eingehalten werden. Wenn Fehler gefunden werden, gibt die Validierung eine Liste mit verständlichen Fehlermeldungen zurück, die dem Benutzer angezeigt werden können. So wird verhindert, dass fehlerhafte Daten in den Prozess gelangen.

### 5.4.6 Azure Subscription Service

Dieser Service übernimmt die eigentliche Kommunikation mit der Azure Management API, um neue Subscriptions zu erstellen. Er authentifiziert sich mit einem Service Principal bei Azure, sendet die Erstellungsanfrage und wartet, bis die Subscription bereitgestellt ist. Anschliessend werden Governance-Tags (Verantwortlicher, Kostenstelle, Organisationseinheit) an die Subscription angehängt. Der Service unterstützt zwei Modi: Im Simulationsmodus werden keine echten Azure-Aufrufe gemacht, sondern nur Fake-IDs generiert – das ist nützlich für Tests oder wenn die notwendigen Azure-Berechtigungen noch nicht vorhanden sind. Im Produktivmodus werden echte Subscriptions erstellt. Der Service behandelt auch Fehler und Timeouts elegant und gibt strukturierte Ergebnisse zurück.

### 5.4.7 Hilfsfunktionen (Helper Functions)

Hier sind verschiedene Hilfsfunktionen gebündelt, die von den Hauptfunktionen verwendet werden. Dazu gehört eine Retry-Session für HTTP-Anfragen, die automatisch Wiederholungsversuche bei Netzwerkfehlern macht. Ausserdem gibt es Funktionen zur Generierung und Verwaltung von Idempotenz-Keys, damit doppelte Anfragen erkannt werden. Der Cache speichert erfolgreich verarbeitete Anfragen für eine Stunde, sodass identische Requests innerhalb dieser Zeit sofort beantwortet werden können, ohne den Prozess erneut zu starten. Diese Hilfsfunktionen machen den Code wartbarer und vermeiden Duplikate.

### 5.4.8 Standalone Worker Entry Point

Dieser Abschnitt enthält die Hauptlogik für den Standalone-Modus des Workers. Wenn die Datei direkt ausgeführt wird (nicht als Azure Function), startet diese Funktion eine Endlosschleife, die kontinuierlich nach External Tasks pollt. Sie initialisiert den Worker, verbindet sich mit Camunda und verarbeitet ankommende Tasks. Nach erfolgreicher Subscription-Erstellung wird optional eine E-Mail an den Antragsteller versendet. Diese Architektur ermöglicht es, den Worker sowohl als Azure Function (getriggert durch Timer) als auch als eigenständige Anwendung (Standalone Container) zu betreiben. Im Standalone-Modus läuft der Worker dauerhaft und ist unabhängiger von der Azure Functions Runtime.

## 5.5 Frontend (Order portal)

Das Frontend dient als Benutzeroberfläche für die Bestellung von Azure Subscriptions und wurde auf Basis mithilfe von Figma entworfenen Designs umgesetzt. Figma wurde als webbasiertes Design- und Prototyping-Werkzeug verwendet um das Formular zu strukturieren und die Benutzerführung umzusetzen. Technisch ist das Frontend bewusst schlank gehalten und besteht ausschliesslich aus statischem HTML und JavaScript. Für ein konsistentes und modernes Erscheinungsbild wird Tailwind CSS eingesetzt.

Das Frontend wird direkt im Camunda-Container unter dem Pfad `/frontend/` ausgeliefert und über den integrierten Tomcat bereitgestellt. Dadurch ist keine zusätzliche Web-Infrastruktur notwendig, und Benutzer greifen über denselben Host sowohl auf das Formular als auch auf die Camunda-REST-API zu.

**Ziele und Aufgaben**
- Erfassung aller benötigten Bestellinformationen mit klarer Validierung
- Starten des Camunda-Prozesses pro ausgewählter Umgebung (dev/test/production)
- Benutzerfreundliche Rückmeldungen (Erfolg/Fehler) inkl. Anzeige der gestarteten Prozessinstanzen

**Ablage und Build**
- Dateien liegen in `frontend/`: `index.html`, `config.js`, `script.js`.
- Beim Image-Build kopiert das Dockerfile die Assets nach `/camunda/webapps/frontend/` (Tomcat liefert sie aus).
- Änderungen am Frontend erfordern einen Rebuild des Camunda-Images und ein Redeploy der Container Instance.

Die Konfiguration des Frontends erfolgt über eine zentrale `config.js`. Dort werden unter anderem der Prozess-Key (SubscriptionOrderProcess), die Basis-URL der Camunda-REST-API sowie Umgebungs- und Versionsinformationen definiert. Standardmässig wird mit relativen Pfaden gearbeitet, was ideal für das Hosting im selben Container ist: Das Frontend liegt unter /frontend, während die REST-API unter /engine-rest erreichbar ist. Für alternative Deployments kann die REST-Basis-URL explizit gesetzt werden, sofern CORS entsprechend konfiguriert ist.

Die eigentliche Logik befindet sich in script.js. Dieses Skript übernimmt die clientseitige Validierung aller Pflichtfelder, inklusive E-Mail-Prüfungen, und bildet aus den Eingaben konsistente Subscription-Namen nach einem festen Schema. Vor dem Start eines Prozesses wird ein CSRF-Token über einen einfachen REST-Aufruf abgeholt und anschliessend bei den Start-Requests korrekt mitgesendet. Der Prozessstart erfolgt direkt über die Camunda-REST-API, wobei für jede ausgewählte Umgebung eine eigene Prozessinstanz gestartet wird. Der Benutzer erhält danach eine zusammengefasste Rückmeldung, die sowohl erfolgreiche Starts als auch eventuelle Teilfehler transparent darstellt.

Der Datenfluss ist dabei bewusst einfach gehalten: Das Frontend kommuniziert ohne Backend-Proxy direkt mit Camunda. Nach dem Abruf des CSRF-Tokens werden die Prozessinstanzen über einen REST-Call gestartet und mit allen relevanten Variablen versorgt, darunter Angaben zu Verantwortlichen, Kostenstelle, Subscription-Typ, Zielumgebung und optionalem Simulationsmodus. Wird mehr als eine Umgebung ausgewählt, entstehen mehrere voneinander unabhängige Prozessinstanzen, was im Erfolgsfall klar im UI angezeigt wird.

Insgesamt unterstützt dieses Frontend einen klar strukturierten, nachvollziehbaren Bestellprozess. Durch die enge Kopplung an Camunda, die einfache Konfigurierbarkeit und das bewusst leichtgewichtige Design bleibt es wartbar und flexibel, während gleichzeitig eine benutzerfreundliche Oberfläche für den PaaS-Subscription-Bestellservice bereitgestellt wird.

> **Design-Hinweis:** Das UI folgt einem in Figma entworfenen Layout (siehe [Quellenverzeichnis](#82-quellenverzeichnis): Figma, Azure Subscription Order Portal).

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
* Figma (2025, Dezember 15). *Azure Subscription Order Portal (UI Design)*. https://www.figma.com/make/qBXbr2Uz0nmhWWTgEZt1Ts/Azure-Subscription-Order-Portal?node-id=0-1&p=f&t=aRLXdBiggQmeQVb3-0

## 8.1 Glossar