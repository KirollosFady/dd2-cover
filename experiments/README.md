# Experiments

The alternatives study and the report items for the slides. Run every command from the
repository root. `run.py` does not use anything in this folder.

Requirements: Python 3.10 or later. `area_delay_curve.py` needs matplotlib only to draw the
plot (`pip install matplotlib`); without a plot file name it prints the table only.

| Script | What it does | Command |
|---|---|---|
| `gen_tree.py` | Writes a random AND2/INV tree with N nodes and random arrival times (fixed seed) | `python experiments/gen_tree.py 500 big.txt 1` |
| `greedy.py` | Alternative 1: greedy cover (biggest matching cell first) vs. dynamic programming; prints the area of each per file | `python experiments/greedy.py tests/cover/visible/*.txt` |
| `runtime.py` | Report 4 and alternative 2: run time of area and timing mode on random trees of 50–2,000 nodes, timing mode with and without Pareto pruning, and arrival times kept per node | `python experiments/runtime.py` |
| `one_order.py` | Report 3: matching AND2 inputs in both orders vs. only one order | `python experiments/one_order.py tests/swap_case.txt` |
| `area_delay_curve.py` | Reports 1 and 2: area and root arrival of the area-mode and timing-mode covers, and the area–delay curve | `python experiments/area_delay_curve.py tests/cover/visible/late.txt late_curve.png` |

To compare greedy and DP on larger trees, generate some first:

```
python experiments/gen_tree.py 1000 t1000.txt 1000
python experiments/greedy.py t1000.txt
```

## Results (project laptop)

| Experiment | Result |
|---|---|
| Greedy vs. DP | Greedy uses 1.9–4.6% more area on random trees of 100–5,000 nodes (late.txt: 14 vs 11), and is about 30% faster (35 vs 53 ms at 5,000 nodes) |
| Pareto pruning | Same answers; 1.1–1.3 arrival times kept per node instead of 2.0–3.2; 55 ms instead of 105 ms at 2,000 nodes |
| One-order matching | `tests/swap_case.txt`: both orders give one AOI21 (area 4); one order only gives NOR2 + AND2 (area 7) |
| late.txt covers | Area mode: area 11, arrival 9. Timing mode: area 14, arrival 8 |

## References

- K. Keutzer, “DAGON: Technology binding and local optimization by DAG matching,” DAC 1987.
- R. Rudell, “Logic Synthesis for VLSI Design,” PhD thesis, UC Berkeley, 1989.
- A. Mishchenko, S. Cho, S. Chatterjee, R. Brayton, “Combinational and sequential mapping with priority cuts,” ICCAD 2007.
