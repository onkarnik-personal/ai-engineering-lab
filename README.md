# AI Engineering Lab

A hands-on path from full-stack engineering to **Applied AI / LLM Engineering**.

Less course-hoarding. More building, breaking, testing, and explaining systems.

## The loop

1. Get a business problem and requirements—not a solution.
2. Design it yourself: UML, data model, API contract, and trade-offs.
3. Get the design reviewed.
4. Implement on a feature branch.
5. Test failure paths, not just the happy path.
6. Open a PR for automated and mentor review.
7. Fix issues and record what you learned.

**You write the code. The mentor asks uncomfortable questions.** That's the point.

## Repository map

| Path | What's there |
|---|---|
| `AGENTS.md` | Mentor rules |
| `assignments/` | Problem briefs; no reference solutions |
| `docs/design/` | Your UML, ERDs, API contracts, and ADRs |
| `progress/` | Skill matrix and retrospectives |
| `.github/ISSUE_TEMPLATE/` | Assignment tracking |
| `.github/PULL_REQUEST_TEMPLATE.md` | PR checklist |
| `.github/workflows/` | CI checks |

## Start here

- [Learner context](MENTOR_CONTEXT.md)
- [Current session handoff](SESSION_HANDOFF.md)

- [Assignment 001 — Reliable Webhook Delivery Service](https://github.com/onkarnik-personal/ai-engineering-lab/issues/1)
- [Mentor rules](AGENTS.md)
- [Skill matrix](progress/skill-matrix.md)

**Design first. No code until the design gate is approved.**

## Workflow conventions

- Branch: `assignment/001-webhook-delivery`
- Design branch: `assignment/001-design`
- PR title: `[Assignment 001] Implement webhook delivery`
- Link the issue with `Closes #1` when the work is actually complete.

Never commit secrets, credentials, or real customer data.
