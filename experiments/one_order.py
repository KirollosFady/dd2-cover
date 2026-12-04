"""Report item 3: what if AND2 inputs were matched in only one order?
Usage: python experiments/one_order.py FILE"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import mapper
from matcher import match
from parser import parse


def match_one_order(pattern, signal, nodes, binding):
    """Same as matcher.match, but never swaps the two AND2 inputs."""
    if isinstance(pattern, str):
        if pattern in binding:
            return [binding] if binding[pattern] == signal else []
        new = dict(binding)
        new[pattern] = signal
        return [new]
    if signal not in nodes:
        return []
    kind, kids = nodes[signal]
    if kind != pattern[0]:
        return []
    if kind == "INV":
        return match_one_order(pattern[1], kids[0], nodes, binding)
    ways = []
    for b in match_one_order(pattern[1], kids[0], nodes, binding):
        ways += match_one_order(pattern[2], kids[1], nodes, b)
    return ways


if __name__ == "__main__":
    _i, nodes, _a, root = parse(sys.argv[1])
    print("Both orders:\n" + mapper.map_area(nodes, root) + "\n")
    mapper.match = match_one_order               # swap the matcher the mapper uses
    print("One order only:\n" + mapper.map_area(nodes, root))
    mapper.match = match