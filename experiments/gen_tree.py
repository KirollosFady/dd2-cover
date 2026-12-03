"""Write a random AND2/INV tree with N nodes.
Usage: python experiments/gen_tree.py N OUTFILE [SEED]"""
import random
import sys


def generate(n, seed=0, n_inputs=8):
    rng = random.Random(seed)
    pis = ["x%d" % i for i in range(n_inputs)]
    lines = [".inputs " + " ".join(pis)]
    lines += [".arrival %s %d" % (p, rng.randint(0, 6)) for p in pis]
    count = [0]

    def build(budget):                    # returns a signal using exactly `budget` nodes
        if budget == 0:
            return rng.choice(pis)
        count[0] += 1
        name = "n%d" % count[0]
        if budget == 1 or rng.random() < 0.35:
            child = build(budget - 1)
            lines.append(".node %s INV %s" % (name, child))
        else:
            left = rng.randint(0, budget - 1)
            a, b = build(left), build(budget - 1 - left)
            lines.append(".node %s AND2 %s %s" % (name, a, b))
        return name

    root = build(n)
    lines.append(".root " + root)
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    n, out = int(sys.argv[1]), sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    with open(out, "w") as f:
        f.write(generate(n, seed))