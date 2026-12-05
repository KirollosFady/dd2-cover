"""Alternative 1: greedy cover (biggest matching cell first) vs. dynamic programming.
Usage: python experiments/greedy.py FILE [FILE ...]"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from library import LIBRARY
from matcher import match
from mapper import map_area
from parser import parse


def size(pattern):
    """How many gates a pattern covers."""
    if isinstance(pattern, str):
        return 0
    return 1 + sum(size(p) for p in pattern[1:])


def greedy(signal, nodes):
    """At each node take the cell that covers the most gates (smaller area on a tie)."""
    if signal not in nodes:
        return 0
    options = []
    for cell, (pattern, area, _d) in LIBRARY.items():
        for binding in match(pattern, signal, nodes, {}):
            options.append((-size(pattern), area, cell, binding))
    _neg, area, _cell, binding = min(options, key=lambda o: o[:3])
    return area + sum(greedy(s, nodes) for s in set(binding.values()))


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    print("%-20s %8s %8s" % ("file", "DP", "greedy"))
    for path in sys.argv[1:]:
        _i, nodes, _a, root = parse(path)
        dp = int(map_area(nodes, root).split()[1])
        print("%-20s %8d %8d" % (os.path.basename(path), dp, greedy(root, nodes)))