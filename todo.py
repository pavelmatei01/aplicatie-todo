#!/usr/bin/env python3
import json
import os
import sys

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(args):
    if not args:
        print("Usage: add <task description>")
        return
    description = " ".join(args)
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({"id": task_id, "description": description, "done": False})
    save_tasks(tasks)
    print(f"Added task [{task_id}]: {description}")


def list_tasks(args, filter_done=None):
    tasks = load_tasks()
    if filter_done is not None:
        tasks = [t for t in tasks if t["done"] == filter_done]
    if not tasks:
        print("No tasks found.")
        return
    for t in tasks:
        status = "[x]" if t["done"] else "[ ]"
        print(f"{t['id']:>3}: {status} {t['description']}")


def complete_task(args):
    if not args:
        print("Usage: complete <id>")
        return
    try:
        task_id = int(args[0])
    except ValueError:
        print("Invalid id.")
        return
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Completed task [{task_id}].")
            return
    print(f"Task [{task_id}] not found.")


def delete_task(args):
    if not args:
        print("Usage: delete <id>")
        return
    try:
        task_id = int(args[0])
    except ValueError:
        print("Invalid id.")
        return
    tasks = load_tasks()
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            del tasks[i]
            save_tasks(tasks)
            print(f"Deleted task [{task_id}].")
            return
    print(f"Task [{task_id}] not found.")


COMMANDS = {
    "add": add_task,
    "list": lambda a: list_tasks(a, filter_done=None),
    "list-pending": lambda a: list_tasks(a, filter_done=False),
    "list-done": lambda a: list_tasks(a, filter_done=True),
    "complete": complete_task,
    "delete": delete_task,
}

HELP_TEXT = """Commands:
  add <task>       Add a new task
  list             List all tasks
  list-pending     List pending tasks
  list-done        List completed tasks
  complete <id>    Mark a task as completed
  delete <id>      Delete a task
  help             Show this help
  exit             Exit the REPL"""


def main():
    print("TODO CLI — type 'help' for commands, 'exit' to quit.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        parts = line.split()
        cmd = parts[0].lower()
        args = parts[1:]
        if cmd in ("exit", "quit"):
            break
        if cmd == "help":
            print(HELP_TEXT)
            continue
        handler = COMMANDS.get(cmd)
        if handler:
            handler(args)
        else:
            print(f"Unknown command: {cmd}. Type 'help' for available commands.")


if __name__ == "__main__":
    main()
