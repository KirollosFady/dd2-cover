# dd2-cover: Tree-Covering Technology Mapper

CSCE 3304 Digital Design II, Project 2 (Option 5), Fall 2026
Kirollos Mounir

## What it does

The input is a logic circuit written as a tree of only two gate types, **AND2** and **INV**.
The program rebuilds that tree from a library of nine standard cells, in two modes:

- **Area mode (`map`):** the combination with the smallest total area.
- **Timing mode (`delay`):** the earliest arrival time at the root, then the smallest area
  among the covers that reach it (area recovery).

| Cell  | Area | Delay |
| ----- | ---- | ----- |
| INV   | 2    | 1     |
| NAND2 | 3    | 1     |
| AND2  | 4    | 2     |
| NOR2  | 3    | 2     |
| NAND3 | 4    | 2     |
| AOI21 | 4    | 2     |
| OAI21 | 4    | 2     |
| XNOR2 | 8    | 3     |
| XOR2  | 8    | 3     |

## Usage

Requires Python 3.10 or later. `run.py` uses the standard library only, nothing to install.

```
python run.py map FILE
python run.py delay FILE
python run.py draw FILE MAPPING > picture.svg
```

`MAPPING` is a file holding the output of `map` or `delay`.

Example input (`nand2.txt`):

```
.inputs a b
.node n1 AND2 a b
.node n2 INV n1
.root n2
```

Output of `map`:

```
AREA 3
NAND2 n2
```

The first line is the total area. After it comes one line per cell used, named by the
node at the top of that cell, with the lines sorted. `delay` prints `DELAY d` first,
then the same lines.

## How it works

1. **Parse:** read the input file into a dictionary of `node -> (gate type, children)`.
2. **Match:** at each node, check which library cells fit the tree there.
   - The two inputs of an AND2 can be matched in either order.
   - A letter that appears twice in a cell (XOR2, XNOR2) must connect to the same signal both times.
3. **Area mode (dynamic programming):** work from the leaves up to the root. Each node's best cost
   is the cell's area plus the best costs of the nodes under that cell's inputs. Ties are
   broken by the alphabetically smaller signature string.
4. **Timing mode (area recovery):** each node keeps a table "arrival time t -> cheapest cover
   arriving by t". A parent builds its table from its children's tables; the root takes the
   earliest time, then its stored area. Only times that make the cover cheaper are kept
   (Pareto pruning).
5. **Draw:** an SVG of the tree, root at the top, each cell in its own colour with thick edges
   inside it and its name above its root node, total area in the title.

## Project structure

| File / folder  | Purpose                                                        |
| -------------- | -------------------------------------------------------------- |
| `run.py`       | Entry point: reads the command and the file                    |
| `parser.py`    | Reads the input tree file                                      |
| `library.py`   | The nine cells: pattern, area, delay                           |
| `matcher.py`   | Checks whether a cell fits at a node                           |
| `mapper.py`    | Area mode: minimum-area cover and output                       |
| `timing.py`    | Timing mode: minimum delay, then area recovery                 |
| `draw.py`      | The `draw` command: SVG picture of a mapping                   |
| `experiments/` | Alternatives study and report experiments (see its README)     |
| `tests/`       | Instructor's public test cases, plus `swap_case.txt` (my own)  |
| `grade.py`     | Instructor's grader, copied from the starter package           |
| `slides.pdf`   | Full slide deck                                                |
| `presentation.pdf` | 10-minute presentation deck                                |

## Testing

```
python grade.py cover --sub .              # all public cases
python grade.py cover --sub . --only core  # core cases only
```

All 7 public cases pass. The area and timing modes were also compared against an
exhaustive solver on 3,000 random small trees, with no differences.

## Alternatives study

Two alternatives were implemented and compared with the main method (details and results in
`slides.pdf` and `experiments/README.md`):

1. **Greedy cover vs. dynamic programming:** greedy takes the biggest matching cell first.
   It is about 30% faster but uses 1.9–4.6% more area on random trees of 100–5,000 nodes.
2. **Pareto pruning vs. keeping every arrival time** in timing mode: same answers, about
   1.2 instead of 2–3 times kept per node, and about 2× faster on 2,000-node trees.

## Status

- [x] Area mode (`map`): all core cases pass
- [x] Timing mode (`delay`): minimum delay, then area recovery
- [x] Visualization (`draw`): SVG of the tree with the chosen cells
- [x] Alternatives study (`experiments/`)
- [x] Slides (`slides.pdf`) and presentation (`presentation.pdf`)
