# Research: Phase I - In-Memory Console Todo App

## Decision: Python CLI Patterns
- **Library**: Standard library `argparse` is overkill for a simple menu; simple `input()` loop is better for the "interactive menu" requirement (FR-001).
- **Architecture**: Service-based approach (TodoService) for CRUD operations to keep logic separate from CLI I/O.
- **Rationale**: Minimal dependencies, easy to test, scales to Phase II requirements.

## Decision: uv Project Setup
- **Tool**: `uv` for dependency management.
- **Rationale**: Fast, reliable, and supports `pyproject.toml` for standard packaging.

## Decision: Data Structure
- **Type**: Dictionary keyed by ID for O(1) lookups/updates.
- **Rationale**: Matches "In-memory storage" requirement perfectly while ensuring unique ID management is efficient.

## Alternatives Considered
- **Rich library**: Considered for CLI UI, but keeping it "Basic Level" (standard text) aligns better with the prompt's simplicity goal for Phase I. Will suggest in ADR if needed.
