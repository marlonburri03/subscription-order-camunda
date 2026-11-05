# Camunda image

The Camunda container is the process engine of the ordering system. It runs the BPMN processes, provides the REST API for the frontend and the worker, offers Tasklist and Cockpit for approvals and monitoring, and also serves the order form, so no separate web hosting is needed.

## Image

The custom image is based on `camunda/camunda-bpm-platform:tomcat-7.23.0`. During the build:

- the BPMN files are copied to a temporary folder,
- the frontend is placed under `/camunda/webapps/frontend`,
- a CORS web fragment for the REST API is added,
- the startup script is copied and made executable.

On start, Camunda (Tomcat) runs as the main process while the script deploys the BPMN definitions in the background.

### Startup script (`camunda-startup.sh`)

The script waits until the REST API is ready and then deploys all BPMN files with `deploy-changed-only=true`, so only new or changed processes are deployed. If a deployment fails (for example because the database is briefly unavailable), the container keeps running and the logs show what happened. It was written with the help of ChatGPT and reviewed.

| Variable | Description | Default |
|---|---|---|
| `CAMUNDA_BASE_URL` | URL of the Camunda REST API | `http://localhost:8080` |
| `CAMUNDA_READY_ATTEMPTS` | Maximum readiness checks | `90` |
| `CAMUNDA_READY_SLEEP` | Seconds between checks | `3` |

Maximum wait: 90 × 3 s = 270 s.

### CORS fragment (`camunda-cors-fragment.xml`)

A Tomcat web fragment that extends the default configuration without replacing `web.xml`. Frontend (`/camunda/webapps/frontend`) and REST API (`/camunda/webapps/engine-rest`) run in the same container, but Tomcat treats different web app contexts as separate security areas, so cross-context requests need CORS headers. `cors.allowed.origins = *` is convenient for development and has to be restricted to explicit origins for production.

## Start-up behaviour

```mermaid
graph TD
    A[Container starts] --> C[Main process: Tomcat]
    A --> D[Background: startup script]
    C --> C1[Load Camunda engine]
    C1 --> C2[REST API on :8080]
    C2 --> C3[Serve frontend]
    D --> D1[Wait for REST API, max ~4.5 min]
    D1 --> D2[Deploy BPMN files]
    D2 --> D3[Script exits]
    C3 --> E[Ready: processes, REST API, frontend]
    D3 --> E
```

## Build and deployment

The pipeline builds the image from `docker/`, `frontend/` and `processes/` and pushes it to Azure Container Registry. The module `infra/modules/container` runs it as a container instance with a managed identity for the registry and the database settings as environment variables.

- **BPMN changes** are rebuilt and deployed by the pipeline; Camunda creates a new process version, running instances keep the old one.
- **Frontend changes** require a new image and a container restart.
