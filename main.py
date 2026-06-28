"""
main.py
-------
Entry point for the Task Manager application.

This file ties together auth.py (login/registration) and tasks.py
(task CRUD operations) into one interactive, menu-driven program.

Run this file to start the application:
    python main.py
"""

import auth
import tasks


def main_menu():
    """Show the welcome menu: register, login, or exit."""
    while True:
        print("=" * 40)
        print("        TASK MANAGER - MAIN MENU")
        print("=" * 40)
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            auth.register()
        elif choice == "2":
            username = auth.login()
            if username:
                task_menu(username)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.\n")


def task_menu(username):
    """
    Show the task management menu for a logged-in user.
    This loop only runs after successful authentication, and only
    operates on the currently logged-in user's own tasks.
    """
    while True:
        print("-" * 40)
        print(f"   TASKS MENU  (logged in as: {username})")
        print("-" * 40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Logout")
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            tasks.add_task(username)
        elif choice == "2":
            tasks.view_tasks(username)
        elif choice == "3":
            tasks.complete_task(username)
        elif choice == "4":
            tasks.delete_task(username)
        elif choice == "5":
            print(f"Logging out {username}...\n")
            break
        else:
            print("Invalid option. Please choose 1-5.\n")


if __name__ == "__main__":
    print("Welcome to the Task Manager!\n")
    main_menu()
