# Assignment 001 — Reliable Webhook Delivery Service

**Difficulty:** Beginner to intermediate  
**Estimated effort:** 4–6 focused days  
**Primary focus:** Python backend engineering, API design, asynchronous work, persistence, reliability, and testing

## Business context

You are building a backend service for a SaaS platform that needs to notify customer-owned systems when important events occur.

Customers want to receive events such as `order.created`, `payment.completed`, or `shipment.dispatched` at HTTPS endpoints they control. Their systems are outside your control: they may be slow, temporarily unavailable, misconfigured, or return errors.

The platform needs a dependable way to manage subscriptions, dispatch events, record delivery history, and recover from temporary failures.

Your task is to design and implement this service.

## Users

- **Platform operator:** publishes business events that should be delivered to interested customers.
- **Customer developer:** registers and manages destination endpoints and inspects delivery outcomes.
- **Receiving system:** an external service that accepts webhook requests.

## Functional requirements

1. A customer can register a destination URL and choose one or more event types to receive.
2. A customer can view, update, enable, disable, and remove their webhook subscriptions.
3. The platform can publish an event with an event type, unique event identifier, creation time, and structured payload.
4. Active subscriptions that match an event type must receive a delivery attempt.
5. The service must retain a history of delivery attempts, including when an attempt occurred and the outcome returned by the receiving system.
6. A successful HTTP response from the receiving system is recorded as a successful delivery.
7. Temporary delivery failures must be retried according to a bounded retry policy. The retry policy must not retry forever.
8. A delivery that exhausts its retry allowance must remain visible as failed, with enough information to investigate it.
9. A customer can inspect the status and attempt history of deliveries associated with their subscriptions.
10. The service must provide a way to identify a delivery consistently across its attempts so that a receiving system can recognize repeat attempts.
11. The receiving system must be able to verify that a webhook request was sent by this service and that the request has not been tampered with.
12. One slow or unavailable receiving endpoint must not prevent unrelated customers' deliveries from making progress.

## Non-functional requirements

- **Reliability:** temporary downstream failures must not silently lose accepted events.
- **Bounded resource use:** slow destinations must not hold application resources indefinitely.
- **Concurrency:** multiple events and destinations must be processed safely under concurrent load.
- **Data integrity:** delivery and attempt history must remain consistent when failures occur.
- **Security:** customers must not be able to access another customer's subscriptions or delivery history.
- **Destination safety:** protect the service from unsafe destination URLs and unintended access to internal network resources.
- **Observability:** operators should be able to understand delivery volume, failures, retry activity, and processing delays.
- **Maintainability:** separate business responsibilities clearly and make important behavior testable.
- **Configuration:** secrets and environment-specific configuration must not be committed to source control.

## Constraints

- Implement the backend in Python.
- Use FastAPI for the HTTP API.
- Use Pydantic v2 for request and response validation.
- Use PostgreSQL for persistent data.
- Use automated tests.
- The implementation must support asynchronous request handling and concurrent delivery processing.
- Do not build a frontend; API documentation is sufficient.
- Use synthetic event payloads and test endpoints only. Never send real customer data.

You may choose supporting libraries and internal design, but document the important trade-offs.

## Acceptance criteria

The assignment is complete when:

- A customer can manage subscriptions for multiple event types.
- Publishing an event results in delivery to the correct active subscriptions.
- Delivery attempts and their outcomes can be inspected later.
- Temporary failures are retried within a bounded policy; exhausted deliveries are visible as failed.
- Duplicate attempts can be recognized by a stable delivery identifier.
- A receiver can verify request authenticity and integrity.
- Concurrent delivery activity does not cause cross-customer data exposure or corrupt delivery history.
- Slow and failing destinations are handled without indefinitely blocking unrelated work.
- Automated tests cover normal behavior, validation errors, authorization boundaries, concurrency-sensitive behavior, and downstream failure cases.
- The service can be run locally from documented setup instructions.
- The design and implementation trade-offs are documented.

## Your submission gates

### Gate 1 — Design (before implementation)

Create and submit your own design artifacts under `docs/design/001/`:

- System context and component views.
- At least one sequence diagram for event publication and delivery.
- Data model / ER diagram.
- Proposed API contract.
- At least two Architecture Decision Records covering meaningful trade-offs.
- A short security and failure-mode analysis.

Open a draft pull request containing only the design artifacts, or link them in this assignment issue. Request mentor review before writing application code.

### Gate 2 — Implementation

After design approval, implement the service on your assignment branch. Include tests, setup instructions, and relevant operational notes.

### Gate 3 — Pull request review

Open a pull request using the repository template. Be prepared to explain:

- How concurrent work is coordinated safely.
- How retries interact with duplicate delivery.
- How failure states are represented.
- How customer isolation is enforced.
- How the service behaves when a receiver is slow or unavailable.
- What the system guarantees, and what it cannot guarantee.

## What is deliberately left to you

This brief does not prescribe your endpoint layout, database schema, internal component boundaries, scheduling mechanism, queue implementation, or exact retry algorithm. Make those decisions, explain them, and defend the trade-offs during design review.

**Do not begin implementation until the design gate is approved.**
