# TODO CLI — Application Specification

## Overview
A command-line TODO list application with a REPL (Read-Eval-Print Loop) interface.  
Tasks are persisted locally in a JSON file (`tasks.json`).

## Commands

| Command          | Description                        | Example            |
|------------------|------------------------------------|--------------------|
| `add <task>`     | Add a new task                     | `add Buy milk`     |
| `list`           | Show all tasks                     | `list`             |
| `list-pending`   | Show only pending (not done) tasks | `list-pending`     |
| `list-done`      | Show only completed tasks          | `list-done`        |
| `complete <id>`  | Mark a task as done                | `complete 1`       |
| `delete <id>`    | Delete a task                      | `delete 1`         |
| `help`           | Display help message               | `help`             |
| `exit` / `quit`  | Exit the REPL                      | `exit`             |

## Data Format (`tasks.json`)
```json
[
  {
    "id": 1,
    "description": "Buy milk",
    "done": false
  }
]
```

## Requirements
- Python 3.8+
- No external dependencies (standard library only).

## File Structure
```
aplicatie-todo/
├── todo.py          # Main application
├── SPEC.md          # This specification
├── requirements.txt # Dependencies (empty, stdlib only)
├── .gitignore       # Git ignore rules
└── tasks.json       # Data file (created at runtime)
```
