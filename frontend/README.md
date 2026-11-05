# Frontend: order form

A static single-page application built with **HTML, Tailwind CSS and vanilla JavaScript**. It is served by the Camunda container under `/camunda/webapps/frontend/`, validates the input in the browser and starts the ordering process through the Camunda REST API. The layout was designed in Figma.

## User flow

The form captures two responsible persons, the organisational unit, project name, cost centre, the desired environments (dev, test, prod) and the subscription type. The browser checks required fields, e-mail formats and that at least one environment is selected. The frontend then requests a CSRF token from Camunda and starts **one process instance per selected environment**. A green banner confirms the order. The frontend only starts the process; the subscription is created later by the [worker](../app/README.md).

## Files

### `index.html`

The complete form with header and branding. Sections: personal details (two responsible persons with name, short name and e-mail), billing information (organisational unit, project, cost centre), subscription type (dropdown), environments (checkboxes) and the terms agreement. The layout is fully responsive.

Input IDs used by `script.js`: `firstResponsibleName`, `firstResponsibleShortname`, `firstResponsibleEmail`, `secondResponsibleName`, `secondResponsibleShortname`, `secondResponsibleEmail`, `institute`, `projectName`, `initialCostcenter`, `subscriptionType`, `environments`, `termsAgreed`.

### `config.js`

```javascript
window.CONFIG = {
    CAMUNDA_BASE_URL: '',                 // empty = same host as Camunda
    PROCESS_KEY: 'SubscriptionOrderProcess',
    API_BASE_URL: '/api',
    ENVIRONMENT: 'development',
    SIMULATION_MODE: true,                // true = no real subscription is created
};
```

### `script.js`

- **Validation:** `validateField()`, `validateEmail()` (pattern `/.+@.+\..+/`) and `validateForm()` check all required fields, at least one environment and the terms agreement.
- **CSRF token:** `fetchCSRFToken()` calls `GET /engine-rest/version` and reads the token from the `X-CSRF-Token` header or the `XSRF-TOKEN` cookie.
- **Start process:** `POST /engine-rest/process-definition/key/SubscriptionOrderProcess/start` with the token in `X-CSRF-Token` and `X-XSRF-TOKEN`, the process variables in the body and `credentials: 'include'`.

Process variables per instance:

| Variable | Value |
|---|---|
| `subscriptionName` | `sub-{unit}-{environment}-{project}`, e.g. `sub-it-prod-myapp` |
| `projectName`, `cost_center`, `subscriptionType`, `environments`, `termsAgreed`, `simulationMode` | From the form or configuration |
| `responsible`, `responsibleEmail` | First responsible person |
| `secondResponsible`, `secondResponsibleEmail` | Second responsible person |
| `orgunit` | Derived from the organisational unit |

## CSRF and CORS

The frontend fetches a token before every start request and sends cookies with `credentials: 'include'`. Note that end-to-end [test 3](../docs/testing.md) showed that the Camunda REST API currently accepts requests without a valid token; the CSRF filter has to be enabled on the server side.

The CORS fragment in [`docker/`](../docker/README.md) is required even though frontend and API share a host, because Tomcat treats the two web app contexts as separate security areas.

## REST endpoints used

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/engine-rest/version` | Fetch the CSRF token |
| `POST` | `/engine-rest/process-definition/key/SubscriptionOrderProcess/start` | Start a process instance |
