# Retrospective

## Lessons learned per sprint

### Sprint 0

![Sprint 0 retrospective](images/sprints/sprint-0-retro.png)

- **Agile estimation is iterative.** Fibonacci story points take practice; estimates improve as the velocity becomes clearer.
- **Automation saves time.** The Jira rule that creates the story structure removed a lot of manual work.
- **DoR and DoD are essential.** Clear entry and exit criteria lead to better results and less rework.
- **Document while you build.** Taking screenshots afterwards meant resetting the backlog, which distorted the burndown chart.

### Sprint 1

![Sprint 1 retrospective](images/sprints/sprint-1-retro.png)

- **Realistic story points.** Lower values than in sprint 0 made planning more reliable; velocity matters more than absolute numbers.
- **Infrastructure as Code is a game changer** for traceability, reproducibility and maintainability.
- **Identify external constraints early.** Docker Hub rate limits blocked deployments; moving to Azure Container Registry was the right fix.
- **A clear MVP sharpens the focus** and prevents over-engineering.

### Sprint 2

![Sprint 2 retrospective](images/sprints/sprint-2-retro.png)

- **Keep it simple.** Camunda's native features were enough; the planned Azure Functions were dropped, reducing complexity, maintenance and cost.
- **Monitor CI/CD resources.** Runner minutes ran out; better planning would have avoided moving to a new namespace.
- **Plan CORS and frontend integration carefully.** Frontend and Camunda container must be aligned precisely to avoid CORS/CSRF problems.
- **End-to-end tests validate the architecture.** Only the full chain (validation → process → approval → provisioning → e-mail) exposed interface issues.
- **The external task pattern is reliable.** Decoupling engine and worker gives robust, fault-tolerant processing with clear retries.

### Sprint 3

![Sprint 3 retrospective](images/sprints/sprint-3-retro.png)

- **Plan holidays realistically.** Absences affect focus directly; exclude them or reduce the sprint scope.
- **Reserve time for UI polish.** Functionality is reached quickly; a good user experience needs planned time.
- **A pipeline-driven setup is stable but slow for small changes.** Plan local test paths early.
- **Central secret handling raises security and complexity.** GitLab secrets and Key Vault with managed identities are clean but make local development harder; accept and document the trade-off.
- **Early architecture decisions pay off.** The external task pattern and the separation of orchestration and execution proved robust and maintainable.
- **Transparency is part of a healthy agile process.** An unfinished story is not a failure if the reasons are communicated and it is carried over cleanly.

### Sprint 4

![Sprint 4 retrospective](images/sprints/sprint-4-retro.png)

- Documenting continuously during development saves a lot of time and stress at the end.
- Testing, infrastructure and process modelling have to go hand in hand for a stable solution.
- Start the presentation and closing work early to avoid unnecessary pressure.

## Technical conclusion

The architecture and technology stack are suitable for productive use in principle. Decoupling orchestration (Camunda) from execution (a standalone worker) through the external task pattern proved robust: retries, exponential backoff and clear error handling, plus independent scaling and maintenance of the worker without affecting the engine.

Automating the infrastructure with OpenTofu took time but paid off. Separate bootstrap, infrastructure and application parts make responsibilities clear, and central state in Azure Blob Storage prevents conflicts. Infrastructure as Code and versioned deployment form the backbone of the solution.

Managed identities, Key Vault and GitLab secrets proved a secure concept: no hard-coded credentials, all secrets central, no manual secret rotation for managed identities. The pipeline deploys infrastructure, images and BPMN in a defined order and catches errors early. `SIMULATION_MODE` was particularly valuable for fast, inexpensive end-to-end tests.

Challenges delivered valuable insights: the CORS and CSRF configuration between frontend and Camunda required precise alignment; the move from Docker Hub to Azure Container Registry showed the importance of identifying external dependencies early; and the balance between pipeline security and development speed is a deliberate, documented trade-off.

The modular design is easy to extend: new external task topics, additional approval steps in the BPMN model and further infrastructure through additional modules. The project shows that fully automated, cloud-native provisioning of Azure subscriptions is technically feasible.

## Personal conclusion

This was one of the biggest technical challenges I had taken on: my first frontend, my first BPMN process and my first work with REST APIs, all in one project. There were moments when I felt stuck. I learned not to give up, to step back once or twice and then move forward again.

Scrum helped a lot: it made me identify risks early, focus on a working MVP and avoid perfectionism. When an approach led into a dead end, I learned to step back, reassess and look for another way. Coming from the backend side, HTML, CSS, JavaScript, CORS, CSRF tokens and asynchronous requests were completely new, and so was translating business logic into a graphical BPMN model and running it in Camunda. These challenges showed me how important it is to leave my comfort zone.

I learned a great deal, technically and in problem solving, perseverance and structured work. Clear interfaces between frontend, backend and process engine, and a lean, understandable BPMN model, are key to maintainability, and I will take that into future projects.

## Next steps

**Before production use**

- Enable the **CSRF filter** in Camunda (see the finding in test 3).
- Serve all traffic over **HTTPS only** and place the application behind an **Application Gateway with WAF**; replace the public IP of the container with private endpoints.
- Host the web front end separately, for example as an Azure Static Web App with enforced HTTPS, with strict **CSP headers**, server-side e-mail validation and **rate limiting**.
- Restrict access to the order form with **Entra ID groups**, e.g. only IT owners of a department may order.
- Run the database across several availability zones.
- Let the worker container pull its image with a managed identity instead of the registry's admin credentials, and disable the registry admin user.
- Replace the pipeline's service principal secret with OIDC federated credentials.

**Functional**

- Send a notification for **rejected orders**.
- Add further **approval paths** (department heads, cost centre owners).
- Offer the form in **English and German**.
