"""Run from the repository root. No network, accounts or paid inference."""
import asyncio
import importlib.util
from pathlib import Path
import sqlite3
import shlex
import subprocess
import sys
import tempfile
import unittest


def load(folder, script="main"):
    path = Path("projects") / folder / (script + ".py")
    spec = importlib.util.spec_from_file_location(folder, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[folder] = module
    spec.loader.exec_module(module)
    return module


class Projects(unittest.TestCase):
    def test_documented_commands(self):
        guides = sorted(Path("projects").glob("*/README.md"))
        self.assertEqual(len(guides), 10)
        with tempfile.TemporaryDirectory() as folder:
            for guide in guides:
                command = guide.read_text().split("```sh\n")[1].splitlines()[0]
                interpreter, program, *args = shlex.split(command)
                self.assertEqual(interpreter, "python3")
                self.assertEqual(Path(program).parent, guide.parent)
                with self.subTest(guide=guide):
                    result = subprocess.run([sys.executable, str(Path(program).resolve()), *args],
                                            timeout=5, cwd=folder, capture_output=True, check=True)
                    self.assertTrue(result.stdout.strip())

    def test_replay_and_conflict(self):
        inbox = load("ticket-inbox")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tickets.db"
            self.assertEqual(inbox.create(path, "A", "k", "drop"), 1)
            self.assertEqual(inbox.create(path, "A", "k", "drop"), 1)
            self.assertEqual(inbox.create(path, "B", "k", "drop"), 2)
            with self.assertRaises(ValueError):
                inbox.create(path, "A", "k", "other")
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM tickets").fetchone()[0], 2)

    def test_sampling(self):
        sample = load("sampler").distribution
        self.assertEqual(sample([2, 1, 0], 1, 1, 1), {0: 1.0})
        self.assertEqual(set(sample([0, 0, 0], 1, 3, .6)), {0, 1})
        self.assertAlmostEqual(sum(sample([1000, 999], .5, 2, .99).values()), 1)
        self.assertGreater(sample([1, 0], .5, 2, 1)[0], sample([1, 0], 2, 2, 1)[0])
        with self.assertRaises(ValueError):
            sample([1], 0, 1, 1)

    def test_router(self):
        route = load("tool-router").route
        self.assertEqual(route('{"tool":"lookup","id":87}'), "open")
        for raw in ['null', 'no', '{"id":true,"tool":"lookup"}', '{"tool":"delete","id":87}',
                    '{"tool":"lookup","id":87,"other":1}']:
            self.assertEqual(route(raw), "invalid")

    def test_retrieval(self):
        r = load("incident-review", "review")
        for q, expected in r.CASES:
            self.assertEqual(r.review(q, r.retrieve(q, 2)), expected)

    def test_loop(self):
        run = load("investigator").run
        self.assertEqual(run(["ticket", "release"], 5)["status"], "verified")
        self.assertEqual(run(["ticket", "release"], 4)["status"], "budget")
        self.assertEqual(run(["ticket"] * 2, 5)["status"], "repeat")
        self.assertEqual(run([], 0)["status"], "abstain")

    def test_checkpoint(self):
        graph = load("checkpoint")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "run.db"
            self.assertEqual(graph.resume(path, "a", False), "review")
            self.assertEqual(graph.resume(path, "a", True), "done")
            self.assertEqual(graph.resume(path, "a", True), "done")
            self.assertEqual(graph.resume(path, "b", False), "review")
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM drafts").fetchone()[0], 1)

    def test_plan(self):
        plan = load("work-plan")
        self.assertEqual(plan.finish(plan.TASKS)["review"], 5)
        for tasks in [{"a": (1, ["b"])}, {"a": (1, ["a"])}]:
            with self.assertRaises(ValueError):
                plan.finish(tasks)

    def test_team(self):
        team = load("worker-pool")
        self.assertEqual(asyncio.run(team.investigate(False))["decision"], "4.3")
        self.assertEqual(asyncio.run(team.investigate(True))["decision"], "abstain")

    def test_scope(self):
        status = load("ticket-mcp").status
        self.assertEqual(status("A", 87), "open")
        self.assertEqual(status("B", 87), "missing")
        self.assertEqual(status("A", 999), "missing")

    def test_gate(self):
        gate = load("release-gate")
        self.assertTrue(gate.score(gate.GOLD, gate.GOLD)["ship"])
        self.assertFalse(gate.score(gate.GOLD, {})["ship"])
        self.assertFalse(gate.score(gate.GOLD, gate.GOLD | {"unknown": "4.3"})["ship"])


if __name__ == "__main__":
    unittest.main()
