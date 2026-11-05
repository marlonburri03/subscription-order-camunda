# Glossary and references

## Glossary

| Term | Definition |
|---|---|
| Application Gateway | Azure load balancer and reverse proxy that can protect applications with a WAF |
| Approval | Process step in which an authorised person approves or rejects a request |
| Azure Container Registry (ACR) | Private registry for container images in Azure |
| Azure Key Vault | Service for storing secrets, keys and certificates centrally |
| Azure subscription | Billing and management container in Azure that sets boundaries for cost, RBAC and governance |
| BPMN 2.0 | Business Process Model and Notation: standard for modelling business processes graphically |
| CORS | Cross-Origin Resource Sharing: defines which web origins may call an API from the browser |
| CSRF | Cross-Site Request Forgery: an attack that sends forged requests on behalf of a user; CSRF tokens prevent it |
| Definition of Ready / Done | Agreed criteria for when a story may be started and when it is complete |
| Docker | Container platform that packages applications with all dependencies |
| End-to-end test | Test of the complete flow: frontend → Camunda → worker → Azure → e-mail |
| Entra ID | Microsoft's identity and access management service |
| Exponential backoff | Retry strategy that increases the delay between attempts exponentially (1 s, 2 s, 4 s, …) |
| External task pattern | Camunda pattern in which an external worker polls for tasks, decoupling engine and execution logic |
| GitLab CI/CD | Automated pipelines in GitLab for build, test and deployment |
| Infrastructure as Code (IaC) | Defining infrastructure as versioned code that is deployed automatically |
| Managed identity | Azure-managed identity that lets an application access resources without passwords |
| MVP / MLP / MMP | Minimum viable, lovable and marketable product: the three releases of the project |
| OpenTofu / Terraform | Infrastructure as Code tools for provisioning cloud infrastructure |
| REST API | HTTP-based interface using standard methods (GET, POST, PUT, DELETE) |
| Scrum / sprint | Agile framework with fixed iterations, here one to three weeks |
| SIMULATION_MODE | Worker mode that returns a fake subscription ID instead of creating a real subscription |
| SMTP | Protocol for sending e-mail, used by the worker for notifications |
| State management | Central storage of the infrastructure state to avoid conflicts |
| User story | Requirement written from a user's perspective |
| WAF | Web Application Firewall that blocks malicious HTTP requests |

## References

- Camunda 7 external tasks: https://docs.camunda.org/manual/7.23/user-guide/process-engine/external-tasks/
- End-to-end governance in Azure with CI/CD: https://learn.microsoft.com/en-us/devops/operate/governance-cicd
- Authenticate Terraform to Azure: https://learn.microsoft.com/en-us/azure/developer/terraform/authenticate-to-azure
- Azure RBAC best practices: https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices
- Azure Container Registry: https://learn.microsoft.com/en-us/azure/container-registry/
- Azure Key Vault: https://learn.microsoft.com/en-us/azure/key-vault/
- Azure CLI: https://learn.microsoft.com/en-us/cli/azure/ · Azure SDK for Python: https://learn.microsoft.com/en-us/python/api/
- OpenTofu: https://opentofu.org/ · GitLab CI/CD: https://docs.gitlab.com/ee/ci/ · Docker: https://docs.docker.com/
- Mad, Sad, Glad retrospective template (Miro): https://miro.com/templates/mad-sad-glad-retrospective/
- Cover image generated with Microsoft Copilot (October 2025). ChatGPT was used for the risk level explanation, the CORS web fragment and the BPMN auto-deploy script; the results were reviewed and adapted. The form layout was designed in Figma.
