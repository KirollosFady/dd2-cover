def match(pattern, signal, nodes, binding):
    """Try to lay `pattern` on top of `signal`.
    Returns a list of every way it fits; each way is a dict letter -> signal."""
    # 1. A letter: it can sit on any signal, but the same letter must
    #    always sit on the same signal.
    if isinstance(pattern, str):
        if pattern in binding:
            return [binding] if binding[pattern] == signal else []
        new = dict(binding)
        new[pattern] = signal
        return [new]

    # 2. A gate in the pattern needs a gate of the same type in the tree.
    if signal not in nodes:          # primary input, not a gate
        return []
    kind, kids = nodes[signal]
    if kind != pattern[0]:
        return []

    if kind == "INV":
        return match(pattern[1], kids[0], nodes, binding)

    # 3. AND2: try the two inputs straight, then swapped.
    ways = []
    for left, right in ((kids[0], kids[1]), (kids[1], kids[0])):
        for b in match(pattern[1], left, nodes, binding):
            ways += match(pattern[2], right, nodes, b)
    return ways