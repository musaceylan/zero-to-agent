"""Offline exercise 006 — PostgreSQL."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE ticket(id INTEGER PRIMARY KEY)")
try:
    with db:
        db.execute("INSERT INTO ticket VALUES (7)")
        raise RuntimeError("audit write failed")
except RuntimeError:
    print("rolled back")
print(db.execute("SELECT COUNT(*) FROM ticket").fetchone()[0])
