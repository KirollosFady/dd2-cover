"""Report items 1 and 2: area-mode vs timing-mode cover, and the area-delay curve.
Usage: python experiments/area_delay_curve.py FILE [PLOT.png]
(the plot needs matplotlib; without it the table is still printed)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import timing
from library import LIBRARY
from matcher import match
from mapper import best_cover
from parser import parse


def cover_arrival(lines, nodes, arrival, root):
    """Root arrival time of a finished cover (list of (cell, node))."""
    roots = {node: cell for cell, node in lines}

    def t(sig):
        if sig not in nodes:
            return arrival.get(sig, 0)
        pattern, _area, delay = LIBRARY[roots[sig]]
        for b in match(pattern, sig, nodes, {}):
            ins = set(b.values())
            if all(s in roots for s in ins if s in nodes):   # inputs are other cells' roots
                return delay + max(t(s) for s in ins)

    return t(root)


if __name__ == "__main__":
    _i, nodes, arrival, root = parse(sys.argv[1])

    area, _s, lines = best_cover(root, nodes, {})
    print("Area mode:   area %d, root arrival %d" % (area, cover_arrival(lines, nodes, arrival, root)))
    timing.PARETO = True
    table = timing.cover_table(root, nodes, arrival, {})
    d = min(table)
    print("Timing mode: area %d, root arrival %d\n" % (table[d][0], d))

    print("root arrival  min area")
    for t in sorted(table):
        print("%12d  %8d" % (t, table[t][0]))

    if len(sys.argv) > 2:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        ts = sorted(table)
        plt.step(ts, [table[t][0] for t in ts], where="post", marker="o", label="min area")
        plt.scatter([d], [table[d][0]], s=120, c="red", zorder=3, label="timing mode")
        plt.scatter([cover_arrival(lines, nodes, arrival, root)], [area], s=120, c="green",
                    zorder=3, label="area mode")
        plt.xlabel("root arrival time")
        plt.ylabel("area")
        plt.title("Area-delay curve: " + os.path.basename(sys.argv[1]))
        plt.legend()
        plt.savefig(sys.argv[2], dpi=150)
        print("\nsaved", sys.argv[2])