from library import LIBRARY
from matcher import match


def best_cover(signal, nodes, memo):
    """Cheapest cover of the subtree under `signal`.
    Returns (area, signature, lines) where lines = [(cell, node), ...]."""
    if signal not in nodes:          # primary input: costs nothing
        return (0, "", [])
    if signal in memo:               # already solved this node
        return memo[signal]

    best = None
    for cell, (pattern, area, _delay) in LIBRARY.items():
        for binding in match(pattern, signal, nodes, {}):
            total = area
            child_sigs = []
            lines = [(cell, signal)]
            for s in set(binding.values()):      # the cover's inputs
                if s in nodes:                   # inputs that are gates need their own cover
                    a, sig, ln = best_cover(s, nodes, memo)
                    total += a
                    child_sigs.append(sig)
                    lines += ln
            signature = cell + "(" + ",".join(sorted(child_sigs)) + ")"
            candidate = (total, signature, lines)
            if best is None or candidate[:2] < best[:2]:   # smaller area, then smaller signature
                best = candidate

    memo[signal] = best
    return best


def map_area(nodes, root):
    area, _sig, lines = best_cover(root, nodes, {})
    out = ["AREA " + str(area)]
    out += sorted(cell + " " + node for cell, node in lines)
    return "\n".join(out)