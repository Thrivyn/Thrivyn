import json
import os

USERS_FILE = "users.json"

# Ensure the file exists
if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, "w") as f:
        json.dump({}, f)

def register_user(username, password, role):
    with open(USERS_FILE, "r") as f:
        users = json.load(f)

    if username in users:
        return False, "Username already exists."

    users[username] = {
        "password": password,
        "role": role
    }

    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

    return True, "Registration successful."

def login_user(username, password):
    with open(USERS_FILE, "r") as f:
        users = json.load(f)

    if username in users and users[username]["password"] == password:
        return True, users[username]["role"]  # Return role along with success
    return False, None
def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def reset_password(username, new_password):
    users = load_users()
    if username not in users:
        return False, "Username does not exist."

    users[username]["password"] = new_password
    save_users(users)
    return True, "Password reset successfully."

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)