---
id: 3
title: Update Constitution for Hackathon II
stage: constitution
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: User
command: sp.constitution
labels: [constitution, hackathon, sdd, evolution]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

"Project: Hackathon II - Todo App Evolution

Core principles:
- Spec-Driven Development (NON-NEGOTIABLE) - All code must be generated via Claude Code from specs, no manual coding
- Phase-Based Evolution - 5 phases in order: Console → Web → Chatbot → Local K8s → Cloud
- Monorepo Organization - Single repository with frontend/backend separation
- Clean Code Standards - Descriptive names, docstrings, proper structure
- WSL 2 for Windows - Use ecture

Constraints:
- No manual coding allowed - must use spec-driven workflow
- All phases must be completed in order
- WSL 2 required for Windows users
- Demo video under 90 seconds for each phase submission

Success criteria:
- All phases completed with working applications
- Specs/plan/tasks traceable for every feature
- Deployed applications at each phase
- Demo videos demonstrating features"

## Response snapshot

The project constitution has been updated to Version 2.0.0 for "Hackathon II - Todo App Evolution".
Core Pillars: Spec-Driven Development (Non-negotiable), Phase-Based Evolution, Monorepo, Clean Code, and WSL 2.

## Outcome

- ✅ Impact: Redefined project governance for the Hackathon lifecycle.
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md.
- 🔁 Next prompts: sp.specify
- 🧠 Reflection: Major version bump (2.0.0) reflecting a complete shift in project scope from a research paper to a technical evolution hackathon.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): none
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): none
