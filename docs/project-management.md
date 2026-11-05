# Project management

## Problem

Azure subscriptions are frequently created by hand in the portal. The process is slow, error-prone and rarely documented, and there is no consistent governance about who requested which subscription and why. The goal was an automated ordering process, modelled in Camunda, that creates subscriptions directly in Azure, standardises the flow, makes it traceable and enforces governance rules automatically.

## Goals

- An end-to-end ordering process in Camunda (BPMN) covering request, approval and creation of subscriptions
- Technical integration of Camunda with Azure via REST API, Azure CLI or OpenTofu
- A Scrum setup with Jira for planning and sprint tracking and GitLab for code, documentation and CI/CD
- Complete documentation with process description, architecture and lessons learned

## Scope

The deliverable is a **working prototype / proof of concept** that can serve as the basis for a later production rollout. Integration into live operations is out of scope.

## Method and tools

The project followed **Scrum** as a one-person team: a one-week sprint 0 followed by four sprints of about three weeks, each with planning, a short recorded review video and a Mad, Sad, Glad retrospective on Miro. Story points were estimated with the Fibonacci sequence, which was new compared with hour-based estimates and improved noticeably from sprint to sprint.

| Area | Tools |
|---|---|
| Planning | Jira (backlog, sprints, timeline, automation rules), Miro |
| Development | VS Code, Camunda Modeler, Python, Docker, Git, GitLab; AI assistants for research and coding support |
| Cloud | Azure portal and CLI, OpenTofu |

### Definition of Ready

- **Content:** clear description following the Scrum template, visible value, acceptance criteria, contribution to the project goals.
- **Technical:** dependencies, required resources, risks and blockers identified.
- **Plannable:** fits into one sprint, split into tasks where needed, estimated, prioritised via the MVP/MLP/MMP label, discussed in sprint planning.

### Definition of Done

- **Implemented:** all acceptance criteria met and tested.
- **Validated:** functional tests or manual checks done; issues analysed and fixed.
- **Documented:** results, decisions and technical steps recorded; changes versioned and linked to Jira.
- **Accepted:** presented in the sprint review, set to *Done*, integrated where relevant.

A Jira automation rule inserted the DoD criteria into every new story.

## Roadmap and timeline

| Sprint | Period | Focus | Release |
|---|---|---|---|
| 0 | 31.10.–06.11.2025 | Setup: GitLab, Jira, Camunda, Azure, backlog | – |
| 1 | 07.11.–27.11.2025 | Process design in BPMN, process logic and approval structure | **MVP**: architecture and a working prototype |
| 2 | 28.11.–18.12.2025 | Integration of Camunda and Azure, provisioning tests | **MLP**: usable, stable, governance tags |
| 3 | 19.12.2025–08.01.2026 | End-to-end flow, logging, error handling, stabilisation | **MMP**: ready for operation |
| 4 | 09.01.–28.01.2026 | Testing, documentation, presentation, lessons learned | – |

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  section Sprints
  Sprint 0 :crit, s0, 2025-10-31, 2025-11-06
  Sprint 1 :s1, 2025-11-07, 2025-11-27
  Sprint 2 :s2, 2025-11-28, 2025-12-18
  Sprint 3 :s3, 2025-12-19, 2026-01-08
  Sprint 4 :s4, 2026-01-09, 2026-01-28
  section Releases
  MVP :milestone, 2025-11-27, 0d
  MLP :milestone, 2025-12-18, 0d
  MMP :milestone, 2026-01-08, 0d
```

![Jira timeline](images/jira-timeline.png)

## Sprints

### Sprint 0: setup

Tools (Jira, GitLab), sprints and product backlog, a Jira automation rule for the story structure, documentation and folder structure, introduction and organisation, and the risk analysis. All stories done.

![Sprint 0 backlog](images/sprints/sprint-0-planning.png)

### Sprint 1: MVP

**Goal:** deploy Camunda and create a first draft of the ordering process. **Result:** reached. The basic process was modelled and deployed to infrastructure provisioned with OpenTofu. Stories: Camunda setup, solution design and concept, high-level architecture, product roadmap, Gantt chart, SWOT analysis. Lowering the story point values compared with sprint 0 made planning more realistic.

![Sprint 1 backlog](images/sprints/sprint-1-planning.png)

### Sprint 2: MLP

**Goal:** integrate Camunda and Azure, including the order form and automated provisioning. **Result:** reached; a demo showed the complete flow from the form through approval to the confirmation e-mail. Stories: provisioning tests with the CLI, REST integration between Camunda and Azure, Azure CLI commands from the workflow, provisioning through the automation, validation of the form input.

![Sprint 2 backlog](images/sprints/sprint-2-planning.png)

### Sprint 3: MMP

**Goal:** stabilise the process for operation. **Result:** MMP released. Done: refactored worker structure, improved infrastructure modules and variables, Azure Key Vault for all secrets. The story for refining the form UI and validation was carried over to sprint 4 because of limited time during the holidays, which is documented transparently.

![Sprint 3 backlog](images/sprints/sprint-3-planning.png)

### Sprint 4: completion

All stories done: form UI and validation, architecture documentation, configuration clean-up across components, end-to-end testing (10 test cases, 9 passed), documentation review, technical and personal reflection, final presentation.

![Sprint 4 backlog](images/sprints/sprint-4-planning.png)

## Risk management

Likelihood and impact were rated from 1 to 5; their product is the risk level: low (1–4), medium (5–9), high (10–14), very high (15–25).

![Initial risk matrix](images/risk-matrix.png)

| ID | Risk | Initial | S1 | S2 | S3 | Final | Mitigation |
|---|---|:-:|:-:|:-:|:-:|:-:|---|
| R1 | Faulty modelling or automation leads to wrong execution | 4 | 3 | 2 | 1 | 1 | Careful modelling, validation rules, tests and simulation |
| R2 | Missing or faulty authentication against Azure | 10 | 10 | 8 | 8 | 4 | Service principal for the pipeline, managed identities for registry and Key Vault, tests |
| R3 | Insecure storage of credentials or secrets | 10 | 10 | 8 | 5 | 4 | Azure Key Vault, no plain-text secrets, restricted access |
| R4 | Unexpected costs from uncontrolled resource creation | 6 | 6 | 6 | 6 | 5 | Governance tags, budget alerts, development environment, simulation mode |
| R5 | Delays caused by technical complexity or dependencies | 9 | 5 | 4 | 3 | 2 | Realistic estimates, buffers, regular status checks |

All risks were monitored per sprint and reduced by an average of about 60 %. At the end, four risks were low and one (cost) medium; no critical risks remained.

## SWOT analysis

| Strengths | Weaknesses |
|---|---|
| **Automation and standardisation:** fewer manual steps and a uniform way of creating subscriptions | **Integration complexity:** connecting Camunda to Azure via API or CLI requires solid know-how and can be error-prone |
| **Governance compliance:** the modelled workflow enforces policies and approvals automatically | **Initial implementation effort:** building the workflow and automation logic takes time, especially the first time |
| **Traceability and transparency:** every order is documented in the Camunda workflow and can be traced at any time | **Prototype character:** the solution is a proof of concept, not optimised for permanent operation |

| Opportunities | Threats |
|---|---|
| **Transfer to operations:** if the concept proves itself, it can be developed further and integrated into daily operations | **Security risks:** insecure handling of secrets or missing access restrictions could open security gaps |
| **Further use cases:** the same principle works for other resources such as resource groups, policies or VMs | **Time constraints:** given scope and complexity, not every feature might be completed within the semester |
| **Better governance strategy:** the automated process can improve the cloud governance architecture in the long term | **Faulty automation:** a misconfigured process could create resources accidentally or cause costs |
