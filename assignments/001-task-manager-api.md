# Assignment 001 — Task Manager API

**Level:** Beginner-friendly Python backend fundamentals  
**Effort:** 1–2 focused sessions; take longer if the concepts need it  
**Goal:** Learn Python backend fundamentals without carrying a large system's complexity.

## Problem

Build a small REST API for managing personal tasks. A task has an ID, title, description, completion status, and creation timestamp.

## Functional requirements

The API must allow a client to:
- Create a task.
- List all tasks.
- Retrieve one task by ID.
- Update a task's fields.
- Delete a task.

It must reject invalid input and return an appropriate error when a requested task does not exist.

## Constraints

- Python.
- FastAPI.
- Pydantic for request validation and data modelling.
- In-memory storage only (a Python collection).
- Test manually with the interactive API docs, curl, or Postman.

**Explicitly out of scope:** database, authentication, Docker, Redis, queues, deployment, frontend, and AI/LLM features.

## Learning objectives

By completing this assignment, practise:
1. Python fundamentals: strings, numbers, booleans, lists, dictionaries, functions, and modules.
2. Type hints and basic Python data modelling.
3. FastAPI application setup and route handlers.
4. HTTP methods, path parameters, and request bodies.
5. Pydantic models and validation.
6. HTTP status codes and error responses.
7. Separating API concerns from business logic and storage.
8. Understanding when a handler should use `def` versus `async def`.

## Acceptance criteria

- All five operations work through HTTP.
- Created tasks receive unique IDs and a creation timestamp.
- Updating a task changes only the supplied fields.
- Invalid payloads are rejected with useful validation responses.
- Missing task IDs return an appropriate not-found response.
- The API can be run locally using documented commands.
- The learner can explain the responsibility of each module and why each handler is synchronous or asynchronous.

## Design gate — before implementation

Before writing application code, submit a short design proposal containing:
- A proposed project/file structure.
- The task representation and where in-memory state will live.
- A brief request flow for one endpoint.
- Your reasoning on Pydantic models versus plain dictionaries for the task data.

Keep it to one page. No UML ceremony required for a five-endpoint CRUD API.

The mentor will review the proposal and ask questions. **Do not start implementation until the design is reviewed.**

## Implementation gate

After design approval, write the code yourself. Use the FastAPI interactive docs or curl/Postman to verify every acceptance criterion. Submit your code as a GitHub PR with run instructions and a short note describing what you found confusing.

## Review questions

Be prepared to explain:
- What is the difference between a path parameter and a request body?
- What does Pydantic validate, and when?
- Why might a dictionary be sufficient for storage but not ideal as an API contract?
- What does `async def` change in FastAPI? Does every endpoint need it?
- What happens if two requests modify the in-memory collection at the same time?

The final question is a discussion prompt, not a demand to introduce concurrency machinery into this assignment.
