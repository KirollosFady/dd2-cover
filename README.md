# dd2-cover: Tree-Covering Technology Mapper

CSCE 3304 Digital Design II, Project 2 (Option 5), Fall 2026
Kirollos Mounir

## What it does

The input is a logic circuit written as a tree of only two gate types, **AND2** and **INV**.
The program rebuilds that tree from a library of nine standard cells and picks the
combination with the **smallest total area**.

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

Requires Python 3.10 or later. Standard library only, nothing to install.

```
python run.py map FILE
python run.py delay FILE
python run.py draw FILE MAPPING > picture.svg
```

Example input (`nand2.txt`):

```
.inputs a b
.node n1 AND2 a b
.node n2 INV n1
.root n2
```

Output:

```
AREA 3
NAND2 n2
```

The first line is the total area. After it comes one line per cell used, named by the
node at the top of that cell, with the lines sorted.

## How it works

1. **Parse:** read the input file into a dictionary of `node -> (gate type, children)`.
2. **Match:** at each node, check which library cells fit the tree there.
   - The two inputs of an AND2 can be matched in either order.
   - A letter that appears twice in a cell (XOR2, XNOR2) must connect to the same signal both times.
3. **Cover (dynamic programming):** work from the leaves up to the root. Each node's best cost
   is the cell's area plus the best costs of the nodes under that cell's inputs. Ties are
   broken by the alphabetically smaller signature string.
4. **Print:** the total area and the sorted list of cells.

## Project structure

| File         | Purpose                                             |
| ------------ | --------------------------------------------------- |
| `run.py`     | Entry point: reads the command and the file         |
| `parser.py`  | Reads the input tree file                           |
| `library.py` | The nine cells: pattern, area, delay                |
| `matcher.py` | Checks whether a cell fits at a node                |
| `mapper.py`  | Finds the minimum-area cover and formats the output |

## Status

- [x] Area mode (`map`): all core cases pass
- [x] Timing mode (`delay`): minimum delay, then area recovery
- [x] Visualization (`draw`): SVG of the tree with the chosen cells
- [ ] Alternatives study (`experiments/`)
