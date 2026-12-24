"""Pause and resume a local draft operation across process restarts."""
import argparse
from contextlib import closing
import sqlite3


def resume(path, thread, approved):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS runs(thread TEXT PRIMARY KEY, stage TEXT)")
        db.execute("CREATE TABLE IF NOT EXISTS drafts(thread TEXT PRIMARY KEY, body TEXT)")
        created = db.execute("INSERT OR IGNORE INTO runs VALUES (?, 'review')", (thread,))
        stage, = db.execute("SELECT stage FROM runs WHERE thread=?", (thread,)).fetchone()
        # Only a previously paused run may consume approval.
        if not created.rowcount and stage == "review" and approved:
            db.execute("INSERT INTO drafts VALUES (?, ?)", (thread, "Check release 4.3"))
            db.execute("UPDATE runs SET stage='done' WHERE thread=?", (thread,))
            return "done"
        return stage


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="checkpoints.db")
    parser.add_argument("--thread", default="ticket87")
    parser.add_argument("--approve", action="store_true")
    args = parser.parse_args()
    print(resume(args.db, args.thread, args.approve))
