import json
import os
from encryption import encrypt_password, decrypt_password

STORAGE_FILE = "storage.json"

def load_data():
    if not os.path.exists(STORAGE_FILE):
        return []

    try:
        with open(STORAGE_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_data(data):
    with open(STORAGE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_entry(website, username, password):
    data = load_data()
    encrypted_pass = encrypt_password(password)

    for entry in data:
        if entry["website"].lower() == website.lower():
            entry["username"] = username
            entry["password"] = encrypted_pass
            save_data(data)
            return "updated"

    data.append({
        "website": website,
        "username": username,
        "password": encrypted_pass
    })

    save_data(data)
    return "added"

def view_entry(website):
    data = load_data()
    for entry in data:
        if entry["website"].lower() == website.lower():
            decrypted = decrypt_password(entry["password"])
            return entry["username"], decrypted
    return None

def delete_entry(website):
    data = load_data()
    new_data = [
        entry for entry in data
        if entry["website"].lower() != website.lower()
    ]

    if len(new_data) == len(data):
        return False

    save_data(new_data)
    return True


# ---------------- NEW FUNCTION ---------------- #

def get_all_websites():
    data = load_data()
    websites = [entry["website"] for entry in data]

    # Optional: sort alphabetically
    websites.sort(key=lambda x: x.lower())

    return websites