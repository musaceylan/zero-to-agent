"""One durable ticket per tenant and request key."""
import argparse
from contextlib import closing
import sqlite3


def create(path, tenant, key, body):
    if not all(x.strip() for x in (tenant, key, body)):
        raise ValueError("empty field")
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS tickets(
            id INTEGER PRIMARY KEY, tenant TEXT NOT NULL, request TEXT NOT NULL,
            body TEXT NOT NULL, UNIQUE(tenant, request))""")
        db.execute("""INSERT INTO tickets(tenant, request, body) VALUES (?,?,?)
                      ON CONFLICT(tenant, request) DO NOTHING""", (tenant, key, body))
        ticket_id, original = db.execute(
            "SELECT id, body FROM tickets WHERE tenant=? AND request=?", (tenant, key)
        ).fetchone()
        if original != body:
            raise ValueError("request key reused for a different body")
        return ticket_id


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="tickets.db")
    parser.add_argument("--key", default="r87")
    parser.add_argument("--body", default="Bluetooth drops on 4.2")
    args = parser.parse_args()
    print("Ticket", create(args.db, "A", args.key, args.body))
