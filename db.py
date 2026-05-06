import json
import os

DB_FILE = "memory.json"

def load_memory():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return []

def save_memory(memory):
    with open(DB_FILE, "w") as f:
        json.dump(memory, f, indent=2)