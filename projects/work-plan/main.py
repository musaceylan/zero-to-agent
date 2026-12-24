"""Earliest finish times on a dependency graph with unlimited workers."""
from graphlib import TopologicalSorter
import argparse

TASKS = {"ticket": (3, []), "release": (4, []), "logs": (2, []),
         "review": (1, ["ticket", "release", "logs"])}


def finish(tasks):
    graph = TopologicalSorter()
    for name, (seconds, parents) in tasks.items():
        if seconds < 0 or set(parents) - tasks.keys():
            raise ValueError(f"bad duration or missing dependency for {name}")
        graph.add(name, *parents)
    end = {}
    for name in graph.static_order():
        duration, parents = tasks[name]
        end[name] = duration + max((end[p] for p in parents), default=0)
    return end


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--release-time", type=int, default=4)
    tasks = TASKS | {"release": (parser.parse_args().release_time, [])}
    print("Finish times", finish(tasks))
    print("Serial time", sum(d for d, _ in tasks.values()))
