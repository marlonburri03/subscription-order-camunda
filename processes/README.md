# BPMN process

The ordering process is modelled in **BPMN 2.0** and uses the external task pattern to separate the process from its technical execution. The model stays stable and changes rarely, while the worker logic can evolve and be deployed independently.

The model was built step by step. During implementation it became clear that the first draft was not realistic enough for an ordering process, so it was reworked into the final model.

## Final model: `Subscription_Order_Process_Final.bpmn`

- **Process key:** `SubscriptionOrderProcess` ("Azure Subscription Order Process")
- **Lanes:** customer (start, form), cloud team (approval), automation (e-mail, provisioning, end events)
- **Flow:**
  1. Start "Fill out order form", triggered by the frontend
  2. External task `send-order-received-email` confirms the order
  3. User task "Approve Subscription Request" for the cloud team with read-only order data and the decision (`approved`, optional `rejectionReason`)
  4. Gateway "Approved?": yes → external task `create-azure-subscription`; no → end "Request Rejected"
  5. End "Subscription Created" with the result variables

| External task | Handled by | Poll interval | Lock duration |
|---|---|---|---|
| `send-order-received-email` | Python worker | ~5 s | 60 s |
| `create-azure-subscription` | Python worker | ~5 s | 60 s |

### Result variables

| Variable | Type | Meaning |
|---|---|---|
| `subscriptionCreated` | Boolean | Subscription was created |
| `subscriptionId` | String | ID of the new subscription |
| `createdAt` | Timestamp | Time of creation |
| `responsibleEmail` | String | Recipient of the confirmation |

## Simulation vs. real mode

The development service principal does not have the permission to create subscriptions, so the worker runs in **simulation mode**: it returns a fake subscription ID, completes the task and sets the result variables so the confirmation can be sent. In real mode the worker calls the Azure API; on errors it reports `fail` with retries and backoff so Camunda can try again later.

## Files

| File | Content |
|---|---|
| `Subscription_Order_Process_Final.bpmn` | Final, deployed process |
| `Subscription_Order_Process.bpmn`, `Sample_Order_Process.bpmn` | Earlier iterations |
| `Subscription_Order_Form.form`, `Sample_Order_Form.form` | Camunda forms used during the iterations |

The definitions are deployed by the Camunda image on start and by the pipeline, and are started via `POST /engine-rest/process-definition/key/SubscriptionOrderProcess/start`. See also the [worker](../app/README.md).
