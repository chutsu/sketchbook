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

::

          A
         / \
        B   C
       /   / \
      D   E   F

    A, B, C, D, E, F


How it Works
------------

1. Add the start node to the queue, and mark it as visited.
2. Remove the node at the front of the queue.
3. Add all of its neighbors that have not been visited to the back of the
   queue, and mark them as visited.
4. Repeat from step 2 until the queue is empty.

For the graph above::

    visit   queue after
    A       B, C
    B       C, D
    C       D, E, F
    D       E, F
    E       F
    F       (empty)

The queue makes sure that all nodes at one distance from the start are visited
before any node that is further away.

Mark a node as visited when it is added to the queue, not when it is removed.
Otherwise a node that can be reached in several ways is added several times.


Shortest Path
-------------

BFS reaches every node with the fewest number of edges, so it finds the
shortest path if all edges have the same weight. To get the path, store the
node that each node was reached from, then follow these back from the goal to
the start. If the edges have different weights use Dijkstra's algorithm.


Complexity
----------

BFS and DFS both take O(V + E) time. BFS often uses more memory than DFS,
because its queue grows with the width of the graph rather than its depth. On
deep and narrow graphs, such as a long chain, it can use less than recursive
DFS.


Applications
------------

Applications of BFS include:

- Finding the shortest path
- Single source and All pairs of shortest paths
- Spanning Tree
- Connectivity testing

BFS is a good choice when the goal is likely to be close to the start, or when
the closest goal is needed. DFS can go deep into the wrong branch first.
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
