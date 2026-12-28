#!/usr/bin/env python3
r"""
Depth First Search (DFS)
========================

DFS stands for "Depth First Search", it starts the traversal from the root node
and explores the search as far as possible from the root node, i.e. depth wise.

::

          A
         / \
        B   C
       /   / \
      D   E   F

    A, B, D, C, E, F

DFS can be done with the help of a ``STACK`` (LIFO) implementation. The
algorithm works in two stages, in the first stage the visited vertices are
pushed onto the stack, and later on when there is no vertex further to visit
those are popped off.

DFS and BFS both take O(V + E) time. DFS often uses less memory than BFS,
because its stack grows with the depth of the graph rather than its width. On
deep and narrow graphs, such as a long chain, recursive DFS can use more, since
its call stack holds the whole path.

Applications of DFS include:

- Cycle detection
- Connectivity testing
- Finding a path between V and W in the graph
- Useful in finding spanning trees & forest

The disadvantage of using DFS is that it is not so useful in finding the
shortest path. It is used to perform a traversal of a general graph and the
idea of DFS is to make a path as long as possible and backtrack to add branches
also as long as possible.
"""


def dfs_recursive(graph, node, visited=None):
  if visited is None:
    visited = set()

  visited.add(node)
  order = [node]
  for neighbor in graph[node]:
    if neighbor not in visited:
      order += dfs_recursive(graph, neighbor, visited)

  return order


def dfs_iterative(graph, start):
  visited = set()
  order = []
  stack = [start]

  while stack:
    node = stack.pop()
    if node in visited:
      continue

    visited.add(node)
    order.append(node)

    # Reversed so that neighbors are visited in the same order as the recursive
    # version, since the last node pushed is the first one popped
    for neighbor in reversed(graph[node]):
      if neighbor not in visited:
        stack.append(neighbor)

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

  expected = ["A", "B", "D", "C", "E", "F"]
  assert dfs_recursive(graph, "A") == expected
  assert dfs_iterative(graph, "A") == expected
  print(dfs_iterative(graph, "A"))
