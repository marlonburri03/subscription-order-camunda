# Azure Subscription Provisioning with Camunda

![Titelbild](./img/Titelbild.png)
*Das Image wurde mit Microsoft Copilot erstellt.*

# Inhaltsverzeichnis

[toc]


&nbsp;

## 1 Einleitung

In dieser Arbeit wird ein Bestellprozess für Azure Subscriptions entwickelt, der die automatisierte und konsistente Bereitstellung von Subscriptions in Microsoft Azure mithilfe des BPMN-Tools Camunda abbildet. Es handelt sich dabei um den ersten von mir modellierten Prozess dieser Art, der sofern sich das Konzept bewährt, direkt im Betrieb eingesetzt werden soll.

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


## 2.2 Aufgabenstellung


## 2.3 Ziele


## 2.4 Terminplan


**Der Zeitplan für die Projektsprints sieht wie folgt aus:**

&nbsp;

## 2.5 Sachmittel


## 2.6 Vorgaben, Methoden und Werkzeuge

&nbsp;

__Test und Validierung:__  

__Risikoanalyse:__  


# 3 Projektplan


## 3.1 Definition of Ready (DoR)

Die Definition of Ready legt fest, welche Voraussetzungen eine User Story erfüllen muss, damit sie ins Sprint Backlog aufgenommen werden kann. Die DoR Kriterien stellen sicher, dass die User Story technisch planbar, fachlich verstanden und innerhalb des Sprint-Zeitrahmens realistisch Umsetzbar ist. Im Rahmen der Semesterarbeit dient die DoR zudem als Qualitätssicherung für die korrekte Vorbereitung jeder User Story.

* __Inhaltliche Anforderungen:__ Die User Story enthält eine klare Beschreibung nach dem im Scrum Framework definierten Schema und beschreibt den fachlichen oder technischen Mehrwert für das Projekt. Die Akzeptanzkriterien wurden definiert und die User Story trägt messbar zu den übergeordneten Zielen der Semesterarbeit bei. 

* __Technische Anforderungen:__ Alle technischen Abhängigkeiten wurden identifiziert. Externe Abhängigkeiten und benötigte Ressourcen sind, falls erforderlich dokumentiert. Potenzielle Risiken und Blocker wurden erkannt und, sofern möglich, vorab behoben.

* __Planbarkeit:__ Die User Story ist so zugeschnitten, dass sie innerhalb eines Sprints abgeschlossen werden kann. Sie wurde bei Bedarf in Tasks oder Subtasks unterteilt, der Aufwand wurde in Story Points geschätzt und die Priorität über das MVP/MLP/MMP-Label definiert. Die Story wurde im Sprint Planning besprochen.

Die Definition of Ready gilt einheitlich für alle User Storys im Projekt und wird nicht individuell in die Beschreibung eingefügt.

&nbsp;

## 3.2 Definition of Done (DoD)

Die Definition of Done beschreibt die Kriterien, die erfüllt sein müssen, damit eine User Story als vollständig abgeschlossen gilt. Sie stellt sicher, dass alle fachlichen, technischen und dokumentarischen Anforderungen erfüllt sind.

* __Umsetzung der Anforderungen:__ Alle Akzeptanzkriterien der User Story wurden vollständig umgesetzt, die Funktionalität wurde getestet und erfüllt den definierten Zweck.

* __Validierung und Qualitätssicherung:__ Funktionale Tests oder manuelle Überprüfungen wurden durchgeführt. Mögliche Probleme oder Abweichungen wurden analysiert und behoben.

* __Dokumentation und Nachvollziehbarkeit:__ Alle Ergebnisse, Entscheidungen und technischen Schritte sind in der Projektdokumentation festgehalten. Änderungen im Repository sind sauber beschrieben, nachvollziehbar versioniert und mit Jira verknüpft.

* __Abnahme und Integration:__ Die User Story wurde im Rahmen der Sprint Review vorgestellt, akzeptiert und in Jira auf Done gesetzt. Falls relevant, wurde die Lösung in das Gesamtprojekt integriert.

Im Jira-Projekt ist eine Automation Rule hinterlegt, die beim Anlegen neuer User Stories automatisch die DoD-Kriterien in das Beschreibungsfeld einfügt. Dadurch wird sichergestellt, dass alle Stories nach denselben Qualitätsmassstäben umgesetzt und überprüft werden.


&nbsp;

## 3.3 Projekt Sprints

### 3.3.1 Sprint 0

Der Sprint 0 bildet den Startpunkt für das gesamte Projekt. In dieser Phase werden die grundlegenden Strukturen, Tools und Rahmenbedingungen geschaffen, damit in den folgenden Sprints effizient gearbeitet werden kann. Neben den technischen Setups werden auch organisatorische und formelle Grundlagen gelegt. Dazu zählen die Erstellung der Projektorganisation, die Einleitung mit Zieldefinition sowie die Risikoanalyse mit entsprechenden Gegenmassnahmen. Diese Elemente bilden das methodische Fundament, um das Projekt nachvollziehbar zu strukturieren und mögliche Herausforderungen frühzeitig zu erkennen. Ziel dieses Sprints ist es, am Ende alle notwendigen Vorbereitungen abgeschlossen zu haben, damit die eigentliche Arbeit, das modelieren und automatisieren des Subscription Bestellprozesses ab Sprint 1 reibungslos starten kann.

__Sprint Planning:__  

Bevor das eigentliche Sprint Planning starten konnte, mussten zuerst die grundlegenden Tools eingerichtet werden. Dazu gehörten insbesondere Jira für die Sprintplanung und das Task-Management sowie GitLab für die Versionsverwaltung und Dokumentation. Erst nachdem diese Basis geschaffen war, konnte mit der eigentlichen Planung des Sprints begonnen werden.

Im nächsten Schritt wurden die Sprints im Jira-Board definiert und das Product Backlog mit den erstellten User Storys befüllt. Einige dieser Stories – wie beispielsweise “Jira Project Setup” – wurden direkt auf Done gesetzt, da sie bereits vor Beginn des Sprint Plannings abgeschlossen waren.

Da im Rahmen dieser Semesterarbeit nur eine Person das gesamte Scrum-Team bildet, entfällt ein separates Backlog Refinement. Stattdessen erfolgt die Schätzung der Story Points direkt im Sprint Planning. Zur Aufwandschätzung wurde die Fibonacci-Sequenz verwendet, um die Komplexität der einzelnen User Storys besser vergleichbar zu machen. Dies ist das erste Mal, dass ich diese Methode anwende, da ich im beruflichen Umfeld bisher mit Stundenschätzungen gearbeitet habe.

Der Sprint 0 wurde bewusst als kürzerer Sprint geplant und dauert eine Woche, vom __31. Oktober__ bis __6. November 2025__. In dieser Zeit werden sämtliche organisatorischen und technischen Vorbereitungen getroffen, damit in den folgenden zweiwöchigen Sprints nahtlos mit der eigentlichen Umsetzung des Projekts gestartet werden kann.

![Sprint0Planning](./img/Sprint0Planning.png)
*Screenshot von meinem Sprint 0 Backlog in Jira.*

__Sprint Review:__ 

__Sprint Retrospective:__ 

### 3.3.2 Sprint 1

__Sprint Planning:__

__Sprint Review:__

__Sprint Retrospective:__ 

### 3.3.3 Sprint 2

__Sprint Planning:__

__Sprint Review:__

__Sprint Retrospective:__ 

### 3.3.4 Sprint 3

__Sprint Planning:__

__Sprint Review:__

__Sprint Retrospective:__ 

### 3.3.5 Sprint 4

__Sprint Planning:__

__Sprint Review:__

__Sprint Retrospective:__ 

# 4 Lösungsdesign


# 5 Umsetzung


# 6 Testverfahren


# 7 Projektabschluss

## 7.1 Technisches Fazit


## 7.2 Persönliches Fazit


## 7.3 Mögliche Weiterentwicklung

# 8 Schlusswort

## 8.2 Quellenverzeichnis
* Microsoft Copilot (2025, Oktober 31). *Prompt: Create a image of the order process for Azure subscriptions.* Microsoft Copilot: https://copilot.microsoft.com/

## 8.1 Glossar