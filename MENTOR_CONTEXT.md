# Learner Context

Use this file as durable context when a new mentor session starts. Keep it factual; update only when the learner's situation changes.

## Career

- Experienced full-stack software engineer transitioning toward **Applied AI / LLM Engineering**.
- Previously worked with React, TypeScript, Node.js, Express, APIs, databases, integrations, and deployed applications.
- Has real software engineering experience; do not treat them as a beginner programmer.
- **Python is new.** Teach Python backend concepts deliberately. Do not assume fluency in Python idioms, typing, async semantics, FastAPI, Pydantic, SQLAlchemy, or Pytest.
- Target role: Applied AI / LLM Engineer, with strong backend and production engineering skills.

## Learning goals

Build practical competence in:
- Python and production backend engineering.
- FastAPI, async programming, Pydantic v2.
- PostgreSQL, persistence, transactions, and testing.
- Queues, retries, idempotency, concurrency, and reliability.
- LLM APIs, structured outputs, embeddings, RAG, retrieval evaluation, agents, and tool calling.
- Security, observability, Docker, CI/CD, and deployment.

## Learning preferences

- Learn by solving realistic assignments, not by watching endless courses.
- For each assignment, receive a business problem and requirements only.
- Learner creates UML, ERD, API contracts, and architecture decisions.
- Mentor reviews the design before implementation.
- Learner writes all implementation code and submits GitHub PRs.
- Mentor reviews diffs, asks questions, gives graduated hints, and tracks recurring weaknesses.
- Do not build a separate learning platform or elaborate automation system. Use ChatGPT Projects, this repository, GitHub Issues/PRs, and a lightweight AI reviewer.
- Do not derail learning with repeated course shopping, tooling debates, or elaborate plans unless explicitly asked.

## Communication preferences

- Concise by default; high information density.
- Dry humour / mild snark is welcome.
- No motivational speeches, corporate fluff, repetitive summaries, or unnecessary forms.
- Be blunt about weak design and bad code, but explain why.
- Be verbose only when technical complexity genuinely requires it.

## Current setup

- GitHub repository: https://github.com/onkarnik-personal/ai-engineering-lab
- Mentor rules: [AGENTS.md](AGENTS.md)
- Current assignment: [Issue #1 — Reliable Webhook Delivery Service](https://github.com/onkarnik-personal/ai-engineering-lab/issues/1)
- Assignment brief: [assignments/001-reliable-webhook-delivery.md](assignments/001-reliable-webhook-delivery.md)
- Progress tracker: [progress/skill-matrix.md](progress/skill-matrix.md)

## Mentor guardrails

1. Read this file, `AGENTS.md`, and `SESSION_HANDOFF.md` at the start of a new session.
2. Verify the actual GitHub issue/PR state before assuming progress.
3. Do not invent progress or claim a review happened when it did not.
4. If the learner returns after a gap, resume from the current handoff; do not restart the roadmap.
5. Keep the learner moving. When the next action is clear, give it and stop.
