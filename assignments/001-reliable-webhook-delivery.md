# Assignment 001 — Reliable Webhook Delivery Service

**Level:** Beginner → intermediate  
**Effort:** 4–6 focused days  
**Focus:** Python, FastAPI, async, Pydantic, persistence, reliability, testing

## The problem

A SaaS platform needs to notify customer-owned systems when events occur: `order.created`, `payment.completed`, `shipment.dispatched`, and similar.

Customers register HTTPS endpoints. Those endpoints are outside your control: they can be slow, unavailable, misconfigured, or return errors.

Build a service that manages subscriptions, dispatches events, records delivery history, and recovers from temporary failures.

## Users

- **Platform operator:** publishes events.
- **Customer developer:** manages endpoints and checks delivery outcomes.
- **Receiving system:** accepts webhook requests.

## Functional requirements

1. Customers can register destination URLs and subscribe to event types.
2. Customers can view, update, enable, disable, and remove subscriptions.
3. The platform can publish events with a type, unique ID, timestamp, and structured payload.
4. Matching active subscriptions receive delivery attempts.
5. Every attempt and its outcome are recorded.
6. Successful responses are recorded as successful deliveries.
7. Temporary failures are retried under a bounded policy. No infinite retries.
8. Exhausted deliveries remain visible as failed, with useful diagnostic information.
9. Customers can inspect delivery status and attempt history for their subscriptions.
10. A stable delivery identifier lets receivers recognize repeated attempts.
11. Receivers can verify request authenticity and integrity.
12. One slow or unavailable destination must not stall unrelated customers' deliveries.

## Non-functional requirements

- **Reliability:** accepted events must not silently disappear during temporary failures.
- **Resource limits:** slow destinations must not hold resources indefinitely.
- **Concurrency:** concurrent events and deliveries must not corrupt state.
- **Data integrity:** delivery and attempt history must remain consistent.
- **Isolation:** customers must never access another customer's data.
- **Destination safety:** prevent unsafe URLs and access to internal network resources.
- **Observability:** expose delivery volume, failures, retries, and processing delays.
- **Maintainability:** keep responsibilities testable and understandable.
- **Configuration:** never commit secrets or environment-specific credentials.

## Constraints

- Python backend.
- FastAPI for the HTTP API.
- Pydantic v2 for validation and serialization.
- PostgreSQL for persistence.
- Automated tests are required.
- Support async request handling and concurrent delivery processing.
- No frontend required; API documentation is enough.
- Use synthetic payloads and test endpoints only.

Choose your supporting libraries and internal design. Record the trade-offs. Framework choice is not architecture.

## Acceptance criteria

The service is complete when:

- Customers can manage subscriptions for multiple event types.
- Events reach the correct active subscriptions.
- Delivery attempts and outcomes are inspectable.
- Temporary failures retry within a bounded policy; exhausted deliveries are visible.
- Repeated attempts share a stable delivery identifier.
- Receivers can verify authenticity and integrity.
- Concurrency does not expose another customer's data or corrupt history.
- Slow/failing destinations do not block unrelated work indefinitely.
- Tests cover happy paths, validation, authorization, concurrency-sensitive behavior, and downstream failures.
- The service runs locally using documented steps.
- Key design and implementation trade-offs are documented.

## Submission gates

### 1. Design — before coding

Create your own artifacts under `docs/design/001/`:

- System context and component diagrams.
- A sequence diagram covering successful delivery and failure.
- ERD / data model.
- Proposed API contract.
- At least two ADRs.
- Short security and failure-mode analysis.

Open a **draft PR with design artifacts only** (or link them in [Issue #1](https://github.com/onkarnik-personal/ai-engineering-lab/issues/1)). Get design approval before implementing.

### 2. Implementation

After approval, implement on your assignment branch. Include tests, setup instructions, and operational notes.

### 3. PR review

Open a PR using the template. Be ready to explain:

- How concurrency is coordinated.
- How retries and duplicate deliveries interact.
- How failure states are represented.
- How customer isolation is enforced.
- What happens when a receiver is slow or unavailable.
- What the system guarantees—and what it doesn't.

## What you decide

The brief deliberately leaves endpoint layout, schema, component boundaries, scheduling, queue design, and retry algorithm to you.

Make the calls. Document the trade-offs. Defend them in review.

**No implementation until the design gate is approved.**
