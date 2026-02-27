import bcrypt
import os

MASTER_FILE = "master.hash"

def set_master_password(password):
    if not password.strip():
        raise ValueError("Master password cannot be empty.")

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    with open(MASTER_FILE, "wb") as f:
        f.write(hashed)

def verify_master_password(password):
    if not os.path.exists(MASTER_FILE):
        return False

    try:
        with open(MASTER_FILE, "rb") as f:
            stored_hash = f.read()

        return bcrypt.checkpw(password.encode(), stored_hash)
    except Exception:
        return False

def master_exists():
    return os.path.exists(MASTER_FILE)