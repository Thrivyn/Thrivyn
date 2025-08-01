import json
import os

# === File paths ===
USER_FILE = "data/users.json"
TASK_FILE = "data/tasks.json"
DELIVERY_FILE = "data/deliveries.json"

# === Ensure folders exist ===
os.makedirs("data", exist_ok=True)

# === Utility functions ===

def load_json(file_path):
    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            json.dump([], f)
    with open(file_path, 'r') as f:
        return json.load(f)

def save_json(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

# === USER MANAGEMENT ===

def add_user(username, role):
    users = load_json(USER_FILE)
    if any(u["username"] == username for u in users):
        return False  # User already exists
    users.append({"username": username, "role": role})
    save_json(USER_FILE, users)
    return True

def get_users():
    return load_json(USER_FILE)

def get_user_role(username):
    users = get_users()
    for user in users:
        if user["username"] == username:
            return user["role"]
    return None

# === TASK MANAGEMENT ===

def assign_task(username, task_description):
    tasks = load_json(TASK_FILE)
    tasks.append({
        "username": username,
        "task": task_description,
        "status": "assigned"
    })
    save_json(TASK_FILE, tasks)

def get_user_tasks(username):
    tasks = load_json(TASK_FILE)
    return [t for t in tasks if t["username"] == username]

def get_all_tasks():
    return load_json(TASK_FILE)

# === DELIVERY MANAGEMENT ===

def record_delivery(username, task_description, pdf_path, image_path=None):
    deliveries = load_json(DELIVERY_FILE)
    deliveries.append({
        "username": username,
        "task": task_description,
        "pdf": pdf_path,
        "image": image_path
    })
    save_json(DELIVERY_FILE, deliveries)

def get_deliveries(username=None):
    deliveries = load_json(DELIVERY_FILE)
    if username:
        return [d for d in deliveries if d["username"] == username]
    return deliveries
# ...existing code...

def save_submission(username, task, work):
    deliveries = load_json(DELIVERY_FILE)
    deliveries.append({
        "username": username,
        "task": task['title'] if isinstance(task, dict) and 'title' in task else str(task),
        "work": work
    })
    save_json(DELIVERY_FILE, deliveries)

# ...existing code...