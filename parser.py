def parse(path):
    """Read a subject-tree file. Returns (inputs, nodes, arrival, root)."""
    tokens = []
    with open(path) as f:
        for line in f:
            tokens += line.split("#", 1)[0].split()   # drop comments, split on spaces

    inputs, nodes, arrival, root = set(), {}, {}, None
    i = 0
    while i < len(tokens):
        word = tokens[i]
        if word == ".inputs":
            i += 1
            while i < len(tokens) and not tokens[i].startswith("."):
                inputs.add(tokens[i])
                i += 1
        elif word == ".arrival":
            arrival[tokens[i + 1]] = int(tokens[i + 2])
            i += 3
        elif word == ".node":
            name, kind = tokens[i + 1], tokens[i + 2]
            n_kids = 1 if kind == "INV" else 2
            nodes[name] = (kind, tokens[i + 3:i + 3 + n_kids])
            i += 3 + n_kids
        elif word == ".root":
            root = tokens[i + 1]
            i += 2
        else:
            raise ValueError("unknown token: " + word)
    return inputs, nodes, arrival, root