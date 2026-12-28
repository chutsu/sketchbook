#!/usr/bin/env python3
r"""
Breadth First Search (BFS)
==========================

BFS stands for "Breadth First Search", it starts the traversal from the root
node and then explores the search in the level by level manner, i.e. as close
as possible from the root node.

BFS can be done with the help of a ``QUEUE`` (FIFO) implementation. This
algorithm works in a single stage. The visited vertices are removed from the
queue and then displayed at once.

BFS and DFS both take O(V + E) time. BFS often uses more memory than DFS,
because its queue grows with the width of the graph rather than its depth. On
deep and narrow graphs, such as a long chain, it can use less than recursive
DFS.

Applications of BFS include:

- Finding the shortest path
- Single source and All pairs of shortest paths
- Spanning Tree
- Connectivity testing

::

          A
         / \
        B   C
       /   / \
      D   E   F

    A, B, C, D, E, F
"""
from collections import deque


def bfs(graph, start):
  visited = {start}
  order = []
  queue = deque([start])

  while queue:
    node = queue.popleft()
    order.append(node)

    # Mark as visited when queued, so that no node is queued twice
    for neighbor in graph[node]:
      if neighbor not in visited:
        visited.add(neighbor)
        queue.append(neighbor)

  return order


if __name__ == "__main__":
  graph = {
      "A": ["B", "C"],
      "B": ["D"],
      "C": ["E", "F"],
      "D": [],
      "E": [],
      "F": [],
  }

  assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
  print(bfs(graph, "A"))
