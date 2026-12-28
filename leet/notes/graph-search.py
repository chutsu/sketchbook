#!/usr/bin/env python3
r"""
Graph Search
============

Notes on DFS and BFS are in their own files:

- Depth first search (DFS): graph-dfs.py
- Breadth first search (BFS): graph-bfs.py


Iterative Deepening Depth First Search (IDDFS)
----------------------------------------------

Iterative Deepening Depth First Search (IDDFS) is a state space search strategy
in which a depth-limited search is run repeatedly, increasing the depth limit
with each iteration until it reaches ``d``, the depth of the shallowest goal
state. IDDFS is equivalent to BFS, but uses much less memory; on each
iteration, it visits the nodes in the search tree in the same order as depth
first search, but the cumulative order in which the nodes are first visited is
effectively breadth-first.

IDDFS combines DFS's space efficiency and BFS's completeness (when branching
factor is finite). It is optimal when the path cost is a non-decreasing
function of the depth of the node. It may seem wasteful at first that IDDFS
visits states multiple times, but this is not the case, since in a tree most of
the nodes are in the bottom level, so it does not matter much if the upper
levels are visited multiple times.
"""


if __name__ == "__main__":
  print(__doc__)
