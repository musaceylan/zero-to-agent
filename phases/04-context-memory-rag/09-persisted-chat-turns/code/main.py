"""Offline exercise 054 — Persisted chat turns."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE turns(thread TEXT, seq INT, body TEXT)")
db.executemany("INSERT INTO turns VALUES(?,?,?)", [("a",2,"ok"), ("b",1,"other"), ("a",1,"hi")])
print(list(db.execute("SELECT body FROM turns WHERE thread=? ORDER BY seq", ("a",))))
