# Python Coding Interview Questions – 40 Solutions

This repository contains Python solutions for all 40 questions in the uploaded interview-question PDF.

## Topics covered
- Arrays and strings
- Hashing and two pointers
- Sliding window and prefix sums
- Sorting and binary search
- Dynamic programming and greedy algorithms
- Stacks and queues
- Graphs (DFS, BFS, Dijkstra, topological sort)
- Backtracking
- Binary trees
- LRU Cache and Min Stack

## Requirements
- Python 3.8+
- No third-party packages are required

## Run
```bash
python python_coding_interview_40_solutions.py
```

The file prints sample outputs for the 40 solutions. Each solution is also defined as a reusable function or class so you can test it with your own inputs.

## Notes
- Question 2 returns unique value-pairs.
- Question 10 preserves duplicate occurrences in the intersection.
- Question 15 treats duplicates as separate positions when finding the kth largest.
- Question 22 uses binary-search partitioning for O(log(min(m, n))) time.
- Question 33 treats 1 as land and 0 as water, with four-directional connections.
- Question 34 expects a weighted adjacency list and non-negative edge weights.
- Question 35 provides separate functions for directed and undirected graphs.
- Question 39 uses level-order serialization with `null` for missing children.
- Question 40 identifies tree nodes by their values; values should be unique for an unambiguous result.
