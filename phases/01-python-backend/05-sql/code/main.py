"""Offline exercise 005 — SQL."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE ticket(status TEXT)")
db.executemany("INSERT INTO ticket VALUES (?)", [("open",), ("closed",), ("open",)])
print(db.execute("SELECT COUNT(*) FROM ticket WHERE status = ?", ("open",)).fetchone()[0])
