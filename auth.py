"""
auth.py
--------
Handles user authentication: registration and login.
Passwords are hashed using SHA-256 with a unique salt per user before
being stored, so plain-text passwords are never written to disk.

User credentials are stored in data/users.json with this structure:
{
    "alice": {"salt": "<hex>", "password_hash": "<hex>"},
    "bob":   {"salt": "<hex>", "password_hash": "<hex>"}
}
"""

import json
import os
import hashlib
import getpass

USERS_FILE = os.path.join(os.path.dirname(__file__), "data", "users.json")


def _ensure_data_file():
    """Make sure the data folder and users file exist."""
    os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)


def _load_users():
    """Load all users from the JSON file into a dictionary."""
    _ensure_data_file()
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def _save_users(users):
    """Persist the users dictionary back to the JSON file."""
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


def _hash_password(password, salt):
    """
    Hash a password with a salt using SHA-256.
    Salting prevents identical passwords from producing identical hashes,
    and protects against precomputed rainbow-table attacks.
    """
    salted = (salt + password).encode("utf-8")
    return hashlib.sha256(salted).hexdigest()


def register():
    """
    Prompt for a new username and password, ensure the username
    is unique, hash the password, and store the new user record.
    Returns True if registration succeeded, False otherwise.
    """
    users = _load_users()

    print("\n--- Register a New Account ---")
    username = input("Choose a username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return False

    if username in users:
        print(f"Sorry, the username '{username}' is already taken. Please try again.")
        return False

    # getpass hides the password as it's typed (won't work in every IDE
    # terminal the same way input() does — see note in README).
    password = getpass.getpass("Choose a password: ")
    confirm = getpass.getpass("Confirm password: ")

    if not password:
        print("Password cannot be empty.")
        return False

    if password != confirm:
        print("Passwords do not match. Registration cancelled.")
        return False

    salt = os.urandom(16).hex()
    password_hash = _hash_password(password, salt)

    users[username] = {
        "salt": salt,
        "password_hash": password_hash
    }
    _save_users(users)

    # Also make sure this user has an (empty) task file created.
    from tasks import _ensure_user_task_file
    _ensure_user_task_file(username)

    print(f"User '{username}' registered successfully! You can now log in.\n")
    return True


def login():
    """
    Prompt for username and password and verify against stored hash.
    Returns the username (str) if login succeeds, otherwise None.
    """
    users = _load_users()

    print("\n--- Login ---")
    username = input("Username: ").strip()

    if username not in users:
        print("No such user found. Please register first.")
        return None

    password = getpass.getpass("Password: ")
    salt = users[username]["salt"]
    password_hash = _hash_password(password, salt)

    if password_hash == users[username]["password_hash"]:
        print(f"\nWelcome back, {username}!\n")
        return username
    else:
        print("Incorrect password.")
        return None
