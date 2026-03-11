# Personal Python Code Examples

This repository contains two algorithm-focused Python samples for admission part 2a.

## Code Sample 1

- File: `src/pathfinding.py`
- Topic: shortest path on weighted 2D grids.
- Algorithms: Dijkstra and A* with deterministic reconstruction.
- Why it is relevant: demonstrates graph modeling, priority queues, admissible heuristic usage, and reusable API design.

## Code Sample 2

- File: `src/weighted_interval_scheduling.py`
- Topic: maximizing total weight of non-overlapping intervals.
- Algorithm: dynamic programming + binary search predecessor lookup.
- Why it is relevant: demonstrates optimal substructure, efficient O(n log n) solution design, and reconstruction of optimal decisions.

## Run tests

```powershell
cd d:\OAS\cvds-personal-code-examples
python -m unittest discover -s tests -v
```
