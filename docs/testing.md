# Testing

## Approach

The tests prove that the end-to-end process (frontend → Camunda → worker/SMTP → Azure) works, that error states are handled and that the infrastructure can be provisioned reproducibly. All tests ran in the development environment with `SIMULATION_MODE` enabled to avoid costs and side effects.

```mermaid
flowchart TD
    A[Define test cases] --> B[Prepare test data and environment]
    B --> C[Run test case]
    C --> D{Passed?}
    D -->|yes| E[Document with evidence]
    D -->|no| F[Analyse and document]
```

> **About the recordings:** the GIFs were recorded in the original environment. Organisation-specific content was removed afterwards: the browser address bar shows a neutral URL, the organisation name in the form is replaced, mailbox and Azure portal views are hidden or replaced by short title cards. The e-mail addresses in the form are test addresses of the author.

## Results

| # | Test case | Result |
|---|---|---|
| 1 | Submit the order form | Passed |
| 2 | Client-side validation of required fields | Passed |
| 3 | CSRF protection of the Camunda REST API | **Failed** |
| 4 | External task processing after approval | Passed |
| 5 | Retry after a worker outage | Passed |
| 6 | Confirmation e-mail after provisioning | Passed |
| 7 | Rejected order creates no subscription | Passed |
| 8 | One process instance per selected environment | Passed |
| 9 | Order received e-mail right after submission | Passed |
| 10 | Complete end-to-end run | Passed |

**9 of 10 test cases passed.** The process from submission through approval to provisioning works reliably. The external task pattern with asynchronous processing and retries proved itself; multi-environment orders, e-mail notifications and error handling work as expected.

### Security finding: missing CSRF protection

Test 3 showed that the Camunda REST API accepts `POST`, `PUT` and `DELETE` requests without a CSRF token (`200` instead of `403`), which would allow cross-site request forgery. Before productive use, the CSRF filter has to be enabled, HTTPS enforced and access restricted to an Application Gateway with WAF (see [retrospective](retrospective.md)).

## Test cases

### 1. Submit the order form

| | |
|---|---|
| Preconditions | Camunda container and worker running, frontend reachable under `/frontend` |
| Steps | 1. Open the form 2. Enter names, e-mails, cost centre, project 3. Select an environment 4. Submit 5. Check the green success banner 6. Check the new task in the Tasklist |
| Expected | The banner appears and a task with the correct subscription name is created |
| Actual | As expected |

![Test 1](images/tests/test-01.gif)

### 2. Client-side validation

| | |
|---|---|
| Preconditions | Frontend available |
| Steps | 1. Leave the name field empty, fill in the rest 2. Submit |
| Expected | Submission is blocked and "Name required" is shown |
| Actual | Submission blocked, message shown, no request sent |

![Test 2](images/tests/test-02.gif)

### 3. CSRF protection of the REST API (negative test)

| | |
|---|---|
| Preconditions | Camunda REST API active, CORS and CSRF configured |
| Steps | 1. `POST` without a token 2. Fetch a token 3. Check the cookies 4. `POST` again with the token |
| Expected | `POST` without a token is rejected with `403`; with a token the process starts |
| Actual | `POST` without a token returned **`200 OK`**; no `XSRF-TOKEN` cookie was set. CSRF protection is not active |
| Result | **Failed**, documented as a security finding |

![Test 3](images/tests/test-03.gif)

### 4. External task processing after approval

| | |
|---|---|
| Preconditions | Worker and Camunda running, approval pending |
| Steps | 1. Submit the form 2. The e-mail task completes automatically 3. Approve the request 4. The worker picks up `create-azure-subscription` 5. The task completes |
| Expected | Approval creates the external task, which the worker processes |
| Actual | As expected |

![Test 4](images/tests/test-04.gif)

### 5. Retry after a worker outage

| | |
|---|---|
| Preconditions | Worker and Camunda running |
| Steps | 1. Submit and approve 2. Stop the worker container 3. Check that the task stays open in Cockpit 4. Start the worker again |
| Expected | The task stays open while the worker is down and is processed after restart |
| Actual | Processed successfully a few seconds after the restart |

![Test 5](images/tests/test-05.gif)

### 6. Confirmation e-mail after provisioning

| | |
|---|---|
| Preconditions | SMTP configured, Key Vault access active, test mailbox |
| Steps | 1. Submit with an e-mail address 2. Approve 3. Check the mailbox and the content |
| Expected | A confirmation with subscription ID and name is sent to `responsibleEmail` |
| Actual | Confirmation delivered |

![Test 6](images/tests/test-06.gif)

### 7. Rejected order

| | |
|---|---|
| Preconditions | Frontend, Camunda and worker running |
| Steps | 1. Submit 2. Set the approval task to *rejected* 3. Check the process history |
| Expected | No subscription and no `create-azure-subscription` task |
| Actual | The process ended after the rejection; no provisioning was triggered. A rejection e-mail is not implemented yet |

![Test 7](images/tests/test-07.gif)

### 8. Multi-environment order

| | |
|---|---|
| Preconditions | Frontend and Camunda running |
| Steps | 1. Select dev and test, not prod 2. Submit 3. Check the banner and Cockpit |
| Expected | Two separate process instances with the environment in the subscription name |
| Actual | Two instances, `sub-it-dev-testcase8` and `sub-it-test-testcase8` |

![Test 8](images/tests/test-08.gif)

### 9. Order received e-mail

| | |
|---|---|
| Preconditions | Worker running, SMTP configured, `send-order-received-email` handled |
| Steps | 1. Submit with an e-mail address 2. Check the mailbox and the time stamp |
| Expected | An "order received" e-mail arrives within about 5–10 seconds, before approval |
| Actual | Arrived after about 6 seconds |

![Test 9](images/tests/test-09.gif)

### 10. End-to-end run

| | |
|---|---|
| Preconditions | All components running, user with approval rights |
| Steps | Submit → order received e-mail → approve → subscription task → confirmation e-mail → process completed |
| Expected | The process runs from start to completion |
| Actual | Completed successfully |

![Test 10](images/tests/test-10.gif)
