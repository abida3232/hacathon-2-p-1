# Data Model: Todo App Phase I

## Task Entity

**Definition**: Represents a single todo item in the application

**Attributes**:
- `id`: integer, unique identifier that auto-increments (starts from 1)
- `description`: string, user-defined description of the task
- `completed`: boolean, indicates whether the task is completed

**Sample Representation**:
```python
{
    "id": 1,
    "description": "Buy groceries",
    "completed": False
}
```

## Task List Collection

**Definition**: In-memory collection that holds all Task entities

**Implementation**: Python list containing Task dictionaries

**Sample Representation**:
```python
[
    {"id": 1, "description": "Buy groceries", "completed": False},
    {"id": 2, "description": "Walk the dog", "completed": True},
    {"id": 3, "description": "Write report", "completed": False}
]
```

## Operations

### Add Task
- Creates a new Task entity with incremented ID
- Sets completed status to False by default
- Adds to the Task List collection

### View Tasks
- Iterates through Task List collection
- Formats output with status indicators ([ ] for incomplete, [x] for complete)

### Mark Complete/Incomplete
- Finds Task by ID
- Updates completed status
- Preserves other attributes unchanged

### Delete Task
- Removes Task from Task List collection
- Does not reuse the ID to maintain consistency

## Validation Rules

- Task descriptions must be non-empty strings
- IDs must be positive integers
- Completed status must be a boolean value
- Task IDs must be unique within the collection