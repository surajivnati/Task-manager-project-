"""
tasks.py
--------
Handles task management for logged-in users: adding, viewing,
marking complete, and deleting tasks.

Each user's tasks are stored in their own JSON file under data/tasks/,
named after their username (e.g., data/tasks/alice.json), so one
user's tasks are never visible to another user.

Each task is stored as a dictionary:
{
    "id": 1,
    "title": "Buy groceries",
    "completed": False
}
"""

import json
import os

TASKS_DIR = os.path.join(os.path.dirname(__file__), "data", "tasks")


def _user_task_file(username):
    """Build the path to a specific user's task file."""
    return os.path.join(TASKS_DIR, f"{username}.json")


def _ensure_user_task_file(username):
    """Create the tasks folder and an empty task file for a user if missing."""
    os.makedirs(TASKS_DIR, exist_ok=True)
    path = _user_task_file(username)
    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump([], f)


def _load_tasks(username):
    """Load a user's tasks from their JSON file."""
    _ensure_user_task_file(username)
    try:
        with open(_user_task_file(username), "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def _save_tasks(username, tasks):
    """Persist a user's tasks back to their JSON file."""
    with open(_user_task_file(username), "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(username):
    """Prompt for a task title and add it to the user's task list."""
    tasks = _load_tasks(username)
    title = input("Enter task description: ").strip()

    if not title:
        print("Task description cannot be empty.")
        return

    new_id = (max((t["id"] for t in tasks), default=0)) + 1
    tasks.append({"id": new_id, "title": title, "completed": False})
    _save_tasks(username, tasks)
    print(f"Task #{new_id} added.\n")


def view_tasks(username):
    """Display all tasks belonging to the logged-in user."""
    tasks = _load_tasks(username)

    if not tasks:
        print("\nYou have no tasks yet.\n")
        return

    print(f"\n--- Tasks for {username} ---")
    for t in tasks:
        status = "✔ Done" if t["completed"] else "✘ Pending"
        print(f"[{t['id']}] {t['title']}  -  {status}")
    print()


def complete_task(username):
    """Mark one of the user's tasks as completed by its ID."""
    tasks = _load_tasks(username)

    if not tasks:
        print("\nYou have no tasks to update.\n")
        return

    view_tasks(username)
    try:
        task_id = int(input("Enter the task ID to mark as completed: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for t in tasks:
        if t["id"] == task_id:
            t["completed"] = True
            _save_tasks(username, tasks)
            print(f"Task #{task_id} marked as completed.\n")
            return

    print(f"No task found with ID {task_id}.\n")


def delete_task(username):
    """Delete one of the user's tasks by its ID."""
    tasks = _load_tasks(username)

    if not tasks:
        print("\nYou have no tasks to delete.\n")
        return

    view_tasks(username)
    try:
        task_id = int(input("Enter the task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    updated_tasks = [t for t in tasks if t["id"] != task_id]

    if len(updated_tasks) == len(tasks):
        print(f"No task found with ID {task_id}.\n")
        return

    _save_tasks(username, updated_tasks)
    print(f"Task #{task_id} deleted.\n")
