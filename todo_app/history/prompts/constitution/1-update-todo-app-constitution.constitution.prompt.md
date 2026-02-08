---
id: 1
title: "Update Todo App Constitution"
stage: constitution
date_iso: 2026-02-06
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: ABC
command: /sp.constitution
labels: ["constitution", "governance", "todo-app"]
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
link_spec: null
link_ticket: null
link_adr: null
link_pr: null
outcome: Successfully updated the constitution file with specific principles for the Todo app project
evaluation: The constitution now contains specific principles aligned with the project's requirements
---

# Update Todo App Constitution

## Prompt Text

```text
[USER INPUT PROVIDED WAS THE SPEC-DRIVEN DEVELOPMENT FRAMEWORK FOR THE TODO APP PROJECT, INCLUDING PRINCIPLES LIKE:
- Use Spec-Driven Development: Never vibe-code or guess; always derive code from written specs
- All features must be implemented iteratively with clear acceptance criteria
- Code must be clean, readable, Pythonic, follow PEP 8, use type hints where helpful
- Use only built-in Python libraries for Phase I (no external packages)
- Data must be stored purely in-memory (lists/dicts); no files or databases yet
- Provide helpful, menu-driven console UX with numbered choices
- Handle all user input errors gracefully (validate inputs, show clear messages, loop back)
- Include basic help / usage instructions in the menu
- Zero tolerance for bugs in core CRUD operations
- Every output must be easy to understand for a beginner-to-intermediate developer
- When generating code, put it in a single well-structured file (todo.py) with comments explaining key parts
- Cite any important design decisions back to the spec/constitution
]
```

## Response Text

Updated the constitution file `.specify/memory/constitution.md` with specific principles for the Todo app project, including:
- Spec-Driven Development principle
- Clean Python Code standards
- In-Memory Storage (Phase I) requirement
- Error Handling (NON-NEGOTIABLE) principle
- User Experience Focus
- Standard Library Only requirement
- Development Standards and Workflow sections
- Governance section with compliance requirements