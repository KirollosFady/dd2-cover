from library import LIBRARY
from matcher import match

PARETO = True        # keep only arrival times that make the cover cheaper (set False to keep all)

def best_by(table, m):
    """Cheapest entry of `table` whose arrival is no later than m (None if none)."""
    ok = [t for t in table if t <= m]
    return table[max(ok)] if ok else None


def cover_table(signal, nodes, arrival, memo):
    """For a gate node, return {t: (area, signature, lines)}:
    the cheapest cover of its subtree whose output arrives no later than t."""
    if signal in memo:
        return memo[signal]

    exact = {}                                   # arrives exactly at t -> best cover
    for cell, (pattern, area, delay) in LIBRARY.items():
        for binding in match(pattern, signal, nodes, {}):
            ins = set(binding.values())
            gates = [s for s in ins if s in nodes]
            pis = [s for s in ins if s not in nodes]
            lo = max([arrival.get(p, 0) for p in pis], default=0)
            tables = [cover_table(g, nodes, arrival, memo) for g in gates]

            # try every possible "latest input arrival" m
            times = {lo} | {t for tb in tables for t in tb if t >= lo}
            for m in times:
                picks = [best_by(tb, m) for tb in tables]
                if None in picks:
                    continue
                total = area + sum(p[0] for p in picks)
                signature = cell + "(" + ",".join(sorted(p[1] for p in picks)) + ")"
                lines = [(cell, signal)] + [ln for p in picks for ln in p[2]]
                t = delay + m
                cand = (total, signature, lines)
                if t not in exact or cand[:2] < exact[t][:2]:
                    exact[t] = cand
    # "exactly at t" -> "no later than t": carry the best one forward in time
    table, best = {}, None
    for t in sorted(exact):
        if best is None or exact[t][:2] < best[:2]:
            best = exact[t]
            table[t] = best              # a later time is only worth keeping if it is cheaper
        elif not PARETO:
            table[t] = best

    memo[signal] = table
    return table


def map_delay(nodes, root, arrival):
    table = cover_table(root, nodes, arrival, {})
    d = min(table)                               # fastest root arrival
    area, _sig, lines = table[d]                 # cheapest cover at that arrival
    out = ["DELAY " + str(d), "AREA " + str(area)]
    out += sorted(cell + " " + node for cell, node in lines)
    return "\n".join(out)