# Interface Contracts: Todo App Phase I

## User Interface Contract

### Main Menu Interface
```
Input: User numeric selection (1-5)
Output: Executes corresponding function or shows error
Valid Range: 1, 2, 3, 4, 5
Invalid Input Behavior: Show error message, return to menu
```

### Add Task Interface
```
Input: Task description string
Precondition: User must be at main menu and select option 1
Processing: Add task to in-memory list with default incomplete status
Output: Confirmation message or error if input invalid
Postcondition: Task appears in task list with unique ID
```

### View Tasks Interface
```
Input: None (called when user selects option 2)
Precondition: Task list exists (even if empty)
Processing: Format and display all tasks with ID and status
Output: Numbered list of tasks with [ ]/[x] indicators
```

### Mark Complete Interface
```
Input: Task ID number
Precondition: Non-empty task list, valid ID provided
Processing: Update task status to completed (True)
Output: Success confirmation or error message
Postcondition: Task shows [x] status when viewed
```

### Mark Incomplete Interface
```
Input: Task ID number
Precondition: Non-empty task list, valid ID provided
Processing: Update task status to incomplete (False)
Output: Success confirmation or error message
Postcondition: Task shows [ ] status when viewed
```

### Delete Task Interface
```
Input: Task ID number
Precondition: Non-empty task list, valid ID provided
Processing: Remove task from in-memory list
Output: Success confirmation or error message
Postcondition: Task no longer appears in task list
```

## Data Contract

### Task Object Structure
```
{
    "id": integer (positive, unique within list),
    "description": string (non-empty),
    "completed": boolean (default False)
}
```

### Task List Structure
```
List of Task objects
Index positions may change after deletions
ID numbers remain constant even after other deletions
```

## Error Contract

### Error Response Format
```
All errors return user to main menu with message:
"Error: [descriptive message]" followed by menu display
```

### Valid Error Conditions
- Invalid menu selection
- Non-existent task ID
- Empty task list when operation requires tasks
- Invalid input type where numeric input expected