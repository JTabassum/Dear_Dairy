import json
import os

ENTRIES_FILE = "entries.json"

def load_all_entries():
    if not os.path.exists(ENTRIES_FILE):
        return {}
    with open(ENTRIES_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_all_entries(data):
    with open(ENTRIES_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

def get_user_entries(username):
    data = load_all_entries()
    return data.get(username, [])

def add_user_entry(username, title, body):
    data = load_all_entries()
    data.setdefault(username, []).append({"title": title, "body": body})
    save_all_entries(data)