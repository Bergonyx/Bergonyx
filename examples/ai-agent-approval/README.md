# AI agent approval · hotel booking

A guest sees a €248 quote and approves it. If the supplier now quotes €249, the worker must stop and present a new proposal. This standalone demonstration uses synthetic data and makes no network calls.

## Run locally

From this directory, use Python 3.10+ with the standard SQLite module. No packages, accounts or API keys are required.

```sh
python approval.py
python -m unittest -v
```

Enter `YES` to claim the proposal. Any other answer declines it. Run the tests to exercise changed quotes, expiry, user separation and concurrent claims.

## Decision flow

```mermaid
flowchart TD
    A["Agent proposes a stay"] --> B["Guest reviews the saved quote"]
    B -->|Decline| C["Stop"]
    B -->|Approve| D["Worker checks current terms"]
    D -->|Changed or expired| E["Request a new proposal"]
    D -->|Match| F["Claim once in SQLite"]
```

The five-minute window starts at proposal creation. The conditional update checks the proposal ID, guest, exact quote, current state and deadline together. A mismatch leaves the original proposal unchanged. A second claim for the same ID fails. Separate proposals have separate IDs.

## Integration boundaries

Only expose the proposal step to an agent. A trusted application must supply the authenticated guest identity, validate dates and amounts, display all relevant terms and collect the decision independently. The demo uses a fixed identity and a local prompt. It omits authentication, supplier calls and persistent audit history.

A claim only reserves the local right to attempt a booking. If a worker stops after claiming or a supplier times out, reconcile the result before retrying. Use a stable supplier idempotency key where supported. A local transaction alone cannot guarantee a single external booking.

[Read the design note](https://www.bergonyx.com/insights/the-moment-an-assistant-needs-approval.html) · [Booking timeouts](https://www.bergonyx.com/insights/when-a-booking-times-out.html)
