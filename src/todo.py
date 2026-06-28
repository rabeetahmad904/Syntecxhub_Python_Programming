import os
import json
from src.utils import print_header, get_choice

# --- Configuration & Path Routing ---
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "tasks.json")

# --- Storage Layer (I/O Operations) ---

def initialize_storage():
    """Defensively ensures that the data directory and file exist safely."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)  # Initialize file with an empty JSON array

def load_tasks() -> list[dict]:
    """Reads and parses task list from file storage. Handles corruption risks."""
    initialize_storage()
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("[-] Warning: Data file corrupted. Starting with an empty session.")
        return []

def save_tasks(tasks: list[dict]):
    """Serializes memory list and commits it securely to disk storage."""
    initialize_storage()
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(tasks, f, indent=4)
    except IOError as e:
        print(f"[-] Critical Error: Failed to write state changes to disk. {e}")

# --- Feature Implementation Layer ---

def view_tasks(tasks: list[dict]):
    """Displays stored tasks cleanly using a professional tabular design layout."""
    if not tasks:
        print("\n📭 Your tracking queue is completely empty.")
        return

    print(f"{'ID':<5} | {'TASK DESCRIPTION':<25} | {'CATEGORY/TAG':<12} | {'STATUS'}")
    print("-" * 60)
    for index, task in enumerate(tasks, start=1):
        status_icon = "✅ Done" if task["completed"] else "⏳ Pending"
        print(f"{index:<5} | {task['title']:<25} | {task['tag'].upper():<12} | {status_icon}")

def add_task(tasks: list[dict]):
    """Captures input details and pushes a new structured payload to storage."""
    print("\n--- Create New Task ---")
    title = input("Enter task description: ").strip()
    if not title:
        print("[-] Title cannot be empty. Operational request aborted.")
        return
    
    tag = input("Enter tag/category (e.g., Work, Study, Chore) [Default: General]: ").strip()
    if not tag:
        tag = "General"
        
    new_payload = {
        "title": title,
        "tag": tag,
        "completed": False
    }
    tasks.append(new_payload)
    save_tasks(tasks)
    print(f"[+] Success: Task tracking record initialized successfully.")

def toggle_task_status(tasks: list[dict]):
    """Toggles status condition flags cleanly on specific structural indexes."""
    view_tasks(tasks)
    if not tasks:
        return
        
    print("\n--- Mark Task Complete/Pending ---")
    try:
        target = int(input("Enter target task ID number: ")) - 1
        if 0 <= target < len(tasks):
            tasks[target]["completed"] = not tasks[target]["completed"]
            save_tasks(tasks)
            print(f"[+] Success: Task state updated to: {'Done' if tasks[target]['completed'] else 'Pending'}")
        else:
            print("[-] Error: Task ID lookup mismatch. Out of range boundaries.")
    except ValueError:
        print("[-] Error: Numerical processing error. Input a valid ID whole number.")

def delete_task(tasks: list[dict]):
    """Splices out targeted index entries out of the global application payload array."""
    view_tasks(tasks)
    if not tasks:
        return
        
    print("\n--- Delete Task Permanently ---")
    try:
        target = int(input("Enter target task ID to purge: ")) - 1
        if 0 <= target < len(tasks):
            purged_item = tasks.pop(target)
            save_tasks(tasks)
            print(f"[+] Purge Completed: Successfully erased record: '{purged_item['title']}'")
        else:
            print("[-] Error: Task ID index target mismatch.")
    except ValueError:
        print("[-] Error: Non-numerical value provided.")

# --- Runtime Module Interface Router ---

def run():
    # Cache system state data mapping directly from storage on launch
    active_tasks = load_tasks()
    
    while True:
        print_header("PROJECT 3: DATA-PERSISTED TO-DO ENGINE")
        print("1. View Current Task Board Queue")
        print("2. Append New Task Record")
        print("3. Toggle Task Completion Status")
        print("4. Purge/Delete Task Record")
        print("5. Commit and Return to Master Menu")
        print("-" * 50)
        
        choice = get_choice("Execute choice (1-5): ", ["1", "2", "3", "4", "5"])
        
        print_header("SUB-SYSTEM EXECUTION ACTION LAYER")
        
        if choice == "1":
            view_tasks(active_tasks)
        elif choice == "2":
            add_task(active_tasks)
        elif choice == "3":
            toggle_task_status(active_tasks)
        elif choice == "4":
            delete_task(active_tasks)
        elif choice == "5":
            break  # Gracefully unwinds current framework run down thread loops
            
        input("\nExecution completed. Press Enter to return to To-Do Dashboard Menu...")