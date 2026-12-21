# AI Engineering Lab

A practical, assignment-driven learning repository for becoming a strong **Applied AI / LLM Engineer**.

The goal is not to collect certificates or copy tutorials. The goal is to independently design, implement, test, review, and deploy production-minded software.

## Learning approach

Every assignment follows the same engineering loop:

1. Read the business brief and clarify requirements.
2. Produce your own system design: UML, data model, API contract, and architecture decisions.
3. Request a design review before implementation.
4. Implement the solution yourself on a feature branch.
5. Add tests, documentation, and operational considerations.
6. Open a pull request and obtain automated plus mentor review.
7. Address feedback, explain trade-offs, and record lessons learned.

**The mentor must not solve the assignment for you.** It should use questions and graduated hints before showing examples. Complete solutions are withheld unless explicitly requested after the learning assessment.

## Repository map

| Path | Purpose |
|---|---|
| `AGENTS.md` | Operating contract for AI mentors and coding agents |
| `assignments/` | Assignment briefs; requirements only |
| `docs/design/` | Your UML, ERDs, API contracts, and architecture notes |
| `progress/` | Skill matrix and assignment retrospective |
| `.github/ISSUE_TEMPLATE/` | Assignment tracking templates |
| `.github/PULL_REQUEST_TEMPLATE.md` | Submission checklist |
| `.github/workflows/` | Automated quality checks |

## Current assignment

- [ ] [Assignment 001 — Reliable Webhook Delivery Service](https://github.com/onkarnik-personal/ai-engineering-lab/issues/1)

Start with the problem brief. Do not begin coding before your design has been reviewed.

## Suggested branch and PR conventions

- Branch: `assignment/001-webhook-delivery`
- Commits: imperative, focused messages (for example, `Add webhook subscription validation`)
- PR title: `[Assignment 001] Implement reliable webhook delivery service`
- Link the assignment issue in the PR using `Closes #1` only when the work is complete.

## Learning principles

- Prefer understanding over speed.
- Explain important design choices in your own words.
- Test failure modes, not just happy paths.
- Treat security, reliability, observability, and maintainability as first-class requirements.
- Never commit secrets, credentials, real customer data, or personal information.

## Progress

See [progress/skill-matrix.md](progress/skill-matrix.md) and update it after each assignment.
