import json
import uuid

DB_FILE = "db.json"


def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f)


def save_ticket(user_id, text):
    db = load_db()

    ticket_id = str(uuid.uuid4())[:8]

    db[ticket_id] = {
        "user_id": user_id,
        "text": text,
        "status": "open"
    }

    save_db(db)
    return ticket_id


def get_ticket(ticket_id):
    db = load_db()
    return db.get(ticket_id)