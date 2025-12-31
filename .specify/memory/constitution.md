<!--
Sync Impact Report
- Version change: 1.0.0 -> 2.0.0
- List of modified principles:
  - Accuracy -> Spec-Driven Development (NON-NEGOTIABLE)
  - Clarity -> Phase-Based Evolution
  - Reproducibility -> Monorepo Organization
  - Rigor -> Clean Code Standards
  - Integrity -> WSL 2 for Windows
- Added sections:
  - Evolution Phases (Console to Cloud)
- Removed sections: none
- Templates requiring updates: none
- Follow-up TODOs: none
-->

# Hackathon II - Todo App Evolution Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All code MUST be generated via Claude Code from specifications. Manual coding is strictly prohibited. Every change must be traceable to a `spec.md`, `plan.md`, and `tasks.md`.

### II. Phase-Based Evolution
The project MUST progress through 5 distinct phases in sequential order:
1. **Console**: CLI-based Todo application.
2. **Web**: Frontend + Backend web application.
3. **Chatbot**: Integration with chat interfaces.
4. **Local K8s**: Deployment to local Kubernetes (e.g., Minikube/Kind).
5. **Cloud**: Deployment to a public cloud provider.

### III. Monorepo Organization
The project MUST use a single repository structure with clear separation between frontend and backend components.

### IV. Clean Code Standards
All generated code MUST adhere to high quality standards:
- Descriptive variable and function names.
- Comprehensive docstrings/comments only where logic is complex.
- Proper modular structure.

### V. WSL 2 for Windows
Development on Windows MUST use WSL 2 (Windows Subsystem for Linux) to ensure environment consistency and compatibility with Linux-based tooling.

## Key Standards & Constraints

### I. Execution Standards
- **No Manual Edits**: Any manual code modification is a violation of the constitution.
- **Ordered Completion**: Phase N+1 cannot start until Phase N is fully verified and demonstrated.
- **Environment**: OS-level commands must be compatible with Ubuntu/Debian via WSL 2.

### II. Submission Standards
- **Demo Videos**: Each phase requires a demo video under 90 seconds.
- **Traceability**: All features must have corresponding Spec/Plan/Tasks artifacts.

## Success Criteria

### I. Project Milestones
- All 5 phases completed with working, verified applications.
- Successful deployment at each evolution step.

### II. Quality Gates
- 100% traceability from spec to implementation.
- All demo videos meet the time constraint and demonstrate required features.

## Governance
This constitution supersedes all individual preferences. Amendments require a major version bump and MUST maintain the core "No manual coding" pillar.

**Version**: 2.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
