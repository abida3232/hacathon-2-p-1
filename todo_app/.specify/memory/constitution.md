<!-- SYNC IMPACT REPORT
Version change: N/A initial version → 1.0.0
List of modified principles: N/A → Spec-Driven Development, Clean Python Code, In-Memory Storage, Error Handling, Beginner-Friendly Output
Added sections: All core principles and sections
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

# Todo App Constitution

## Core Principles

### Spec-Driven Development
All features must be developed from detailed specifications. Never develop without clear, approved specifications defining the requirements and implementation approach.

### Clean Python Code
Code must be clean, readable, Pythonic, follow PEP 8 standards, and use type hints where helpful. Maintain simplicity and clarity for all developers.

### In-Memory Storage (Phase I)
Data must be stored purely in-memory (using lists/dicts) for Phase I. No external databases or file persistence until future phases as specified.

### Error Handling (NON-NEGOTIABLE)
Handle all user input errors gracefully with validation, clear error messages, and appropriate program flow. No crashes on invalid inputs.

### User Experience Focus
Provide helpful, menu-driven console UX with numbered choices. Include basic help/usage instructions in the menu for a smooth user experience.

### Standard Library Only
Use only built-in Python libraries for Phase I (no external packages). Maintain purity of stdlib usage for portability and simplicity.

## Development Standards

Technology Stack: Pure Python with standard library only for Phase I
Code Quality: Zero tolerance for bugs in core CRUD operations
Documentation: Include comments explaining key parts of the code
Structure: Single well-structured file (todo.py) for initial implementation

## Development Workflow

Spec First: Never begin coding without an approved specification
Iterative Development: Implement features with clear acceptance criteria
Validation: All implementations must match the approved specification exactly
Testing: Basic manual testing required before committing changes
Review: All code changes must be reviewed against specification compliance

## Governance

All development must comply with these principles. Changes to this constitution require formal approval and documentation. All team members must follow the Spec-Driven Development workflow outlined in this document.

Core features must be implemented before considering additional enhancements. MVP functionality (Add, View, Complete, Delete tasks) takes priority over polish features.

**Version**: 1.0.0 | **Ratified**: 2026-02-06 | **Last Amended**: 2026-02-06
