from html import escape

from library import LIBRARY
from matcher import match

COLORS = ["#e6194b", "#3cb44b", "#4363d8", "#f58231", "#911eb4",
          "#42d4f4", "#f032e6", "#9a6324", "#469990", "#808000"]
DX, DY = 70, 80                                  # spacing between leaves / levels


def read_mapping(path):
    """Read the output of map/delay. Returns (area, delay, [(cell, root_node), ...])."""
    area, delay, cells = None, None, []
    with open(path) as f:
        for line in f:
            w = line.split()
            if not w:
                continue
            if w[0] == "AREA":
                area = int(w[1])
            elif w[0] == "DELAY":
                delay = int(w[1])
            else:
                cells.append((w[0], w[1]))
    return area, delay, cells


def covered_nodes(cell, root, nodes, roots):
    """The tree nodes inside `cell` when it is placed at `root`."""
    for binding in match(LIBRARY[cell][0], root, nodes, {}):
        ins = set(binding.values())
        if all(s in roots for s in ins if s in nodes):   # inputs are other cells' roots
            inside, todo = [], [root]
            while todo:
                s = todo.pop()
                if s in ins or s not in nodes:
                    continue
                inside.append(s)
                todo += nodes[s][1]
            return inside
    return [root]


def layout(nodes, root):
    """Place every node: leaves get x = 0, 1, 2 ... ; a gate sits above the middle of its children."""
    items, edges, next_x = [], [], [0]

    def place(sig, depth, uid):
        if sig not in nodes:                     # primary input: one box per leaf
            x = next_x[0]
            next_x[0] += 1
            items.append((uid, sig, None, x, depth))
            return x
        kids = nodes[sig][1]
        xs = []
        for i, k in enumerate(kids):
            kid_uid = k if k in nodes else (sig, i)
            xs.append(place(k, depth + 1, kid_uid))
            edges.append((uid, kid_uid))
        x = sum(xs) / len(xs)
        items.append((uid, sig, nodes[sig][0], x, depth))
        return x

    place(root, 0, root)
    return items, edges, next_x[0]


def draw(nodes, root, mapping_path):
    area, delay, cells = read_mapping(mapping_path)
    roots = {node for _cell, node in cells}

    owner = {}                                   # node -> index of the cell covering it
    for i, (cell, r) in enumerate(cells):
        for n in covered_nodes(cell, r, nodes, roots):
            owner[n] = i

    items, edges, n_leaves = layout(nodes, root)
    pos = {uid: (40 + x * DX, 70 + d * DY) for uid, _s, _k, x, d in items}
    width = 80 + max(n_leaves - 1, 1) * DX
    height = 110 + max(d for *_r, d in items) * DY

    title = "Total area: " + str(area) + ("   Delay: " + str(delay) if delay is not None else "")
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
           'font-family="sans-serif">' % (width, height, width, height),
           "<title>" + escape(title) + "</title>",
           '<rect width="100%" height="100%" fill="white"/>',
           '<text x="10" y="22" font-size="16" font-weight="bold">' + escape(title) + "</text>"]

    for a, b in edges:                           # thick coloured edge = inside one cell
        (x1, y1), (x2, y2) = pos[a], pos[b]
        same = a in owner and b in owner and owner[a] == owner[b]
        style = ('stroke="%s" stroke-width="6"' % COLORS[owner[a] % len(COLORS)]
                 if same else 'stroke="#999" stroke-width="1.5"')
        out.append('<line x1="%g" y1="%g" x2="%g" y2="%g" %s/>' % (x1, y1, x2, y2, style))

    for uid, sig, kind, _x, _d in items:
        x, y = pos[uid]
        if kind is None:                         # primary input
            out.append('<rect x="%g" y="%g" width="30" height="22" fill="#eee" stroke="#333"/>'
                       % (x - 15, y - 11))
            out.append('<text x="%g" y="%g" font-size="12" text-anchor="middle">%s</text>'
                       % (x, y + 4, escape(sig)))
            continue
        color = COLORS[owner.get(sig, 0) % len(COLORS)]
        out.append('<circle cx="%g" cy="%g" r="22" fill="%s" fill-opacity="0.25" stroke="%s" '
                   'stroke-width="2"/>' % (x, y, color, color))
        out.append('<text x="%g" y="%g" font-size="9" text-anchor="middle">%s %s</text>'
                   % (x, y + 3, escape(sig), kind))

    for i, (cell, r) in enumerate(cells):        # cell name above its root node
        x, y = pos[r]
        out.append('<text x="%g" y="%g" font-size="12" font-weight="bold" fill="%s" '
                   'text-anchor="middle">%s</text>' % (x, y - 28, COLORS[i % len(COLORS)], cell))

    out.append("</svg>")
    return "\n".join(out)