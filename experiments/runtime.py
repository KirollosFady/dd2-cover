"""Report item 4 + alternative 2: run time of both modes on growing random trees,
and timing mode with Pareto pruning vs. keeping every arrival time.
Usage: python experiments/runtime.py"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import timing
from gen_tree import generate
from mapper import best_cover
from parser import parse


def load(text):
    path = "_tmp_tree.txt"
    with open(path, "w") as f:
        f.write(text)
    tree = parse(path)
    os.remove(path)
    return tree


def clock(fn):
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    print("%6s %10s %12s %10s %12s %10s" %
          ("nodes", "area(s)", "timing(s)", "times/node", "no-prune(s)", "times/node"))
    for n in (50, 100, 250, 500, 1000, 2000):
        _i, nodes, arrival, root = load(generate(n, seed=n))
        t_area = clock(lambda: best_cover(root, nodes, {}))
        row = []
        for pareto in (True, False):
            timing.PARETO = pareto
            memo = {}
            t = clock(lambda: timing.cover_table(root, nodes, arrival, memo))
            kept = sum(len(tb) for tb in memo.values()) / len(memo)
            row += [t, kept]
        print("%6d %10.3f %12.3f %10.1f %12.3f %10.1f" % (n, t_area, *row))
    timing.PARETO = True