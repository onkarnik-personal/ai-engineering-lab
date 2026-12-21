# Session Handoff

Last updated: 2026-12-21

## Current state
- Assignment 001 is now **Task Manager API**: [brief](assignments/001-task-manager-api.md).
- GitHub Issue #1 tracks the assignment. No design submission or implementation PR exists yet.
- Scope is intentionally small: Python, FastAPI, Pydantic, in-memory storage. No database, auth, Docker, Redis, queues, or deployment.

## Next action
Submit a short design proposal before coding:
1. Proposed project/file structure.
2. Task representation and location of in-memory state.
3. Request flow for one endpoint.
4. Why use Pydantic models versus plain dictionaries for task data.

Keep it to one page. Wait for mentor review before implementation.

## Learning focus
Python fundamentals, modules, type hints, FastAPI routing, request validation, path parameters, HTTP status codes, error handling, and sync versus async handlers.

## Session decisions
- Start with a deliberately small CRUD API to absorb Python backend fundamentals.
- Learner writes all implementation code; mentor reviews design and then reviews the PR.
- No custom learning platform or unnecessary infrastructure.
