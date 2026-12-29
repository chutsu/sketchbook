#!/usr/bin/env python3
r"""
Kruskals Algorithm
==================

Kruskal's is a greedy algorithm used to find the Minimum Spanning Tree (MST) of
a weighted graph. In plain English: it finds the cheapest way to connect all
"nodes" (like cities or servers) without creating any loops.

A spanning tree connects all V nodes with exactly V - 1 edges. The minimum
spanning tree is the one with the smallest total weight. There can be more than
one if some edges have the same weight.


How it Works
------------

1. Sort all edges by weight.
2. Take the edge with the smallest weight. If its two nodes are not connected
   yet add it to the tree, otherwise skip it since it would create a loop.
3. Repeat step 2 for the next edge, until all edges are checked. It is possible
   to stop early once the tree has V - 1 edges.

For the graph in the example below::

    0 --1-- 1
    |     / |
    3   2   5
    | /     |
    2 --4-- 3

    edge    weight   groups after
    0 - 1   1        {0, 1} {2} {3}
    1 - 2   2        {0, 1, 2} {3}
    0 - 2   3        skipped, 0 and 2 are already connected
    2 - 3   4        {0, 1, 2, 3}
    1 - 3   5        skipped, 1 and 3 are already connected

The tree has the edges 0 - 1, 1 - 2 and 2 - 3, with a total weight of 7.


Detecting Loops with Union Find
-------------------------------

Union find keeps track of which nodes are connected. Every node starts in its
own group, and adding an edge merges the groups of its two nodes. If both are
already in the same group, then a path between them exists and the edge would
create a loop. In that case ``union()`` returns false.


Why Greedy Works
----------------

Split the nodes in any two sets. The cheapest edge between the two sets is
always part of a minimum spanning tree, because the sets have to be connected
somehow and no other edge does it for less. When Kruskal's algorithm adds an
edge, it is the cheapest one that leaves the group of one of its nodes.


Complexity
----------

- Time: O(E log E), sorting the edges takes the most time
- Space: O(V) for union find


Notes
-----

- If the graph is not connected, the result is a minimum spanning tree for each
  of its parts (a minimum spanning forest).
- The edges have no direction, and the weights can be negative.
- Prim's algorithm also finds a minimum spanning tree. It grows a single tree
  from a start node using a priority queue, and is often the better choice if
  the graph has many edges.
"""

class UnionFind:
  def __init__(self, n):
    self.parent = list(range(n))
    self.rank = [1] * n

  def find(self, i):
    if self.parent[i] != i:
      self.parent[i] = self.find(self.parent[i])
    return self.parent[i]

  def union(self, i, j):
    root_i = self.find(i)
    root_j = self.find(j)

    if root_i == root_j:
      return False

    if self.rank[root_i] < self.rank[root_j]:
      self.parent[root_i] = root_j
      self.rank[root_j] += self.rank[root_i]
    else:
      self.parent[root_j] = root_i
      self.rank[root_i] += self.rank[root_j]

    return True


def kruskals(num_nodes, edges):
  # Edges is a list of [u, v, weight]
  # 1. Sort edges by weight
  edges.sort(key=lambda x: x[2])

  uf = UnionFind(num_nodes)
  mst_weight = 0
  mst_edges = []

  for u, v, weight in edges:
    if uf.union(u, v):
      mst_weight += weight
      mst_edges.append((u, v, weight))

  return mst_weight, mst_edges


if __name__ == "__main__":
  # Edges are [u, v, weight]
  edges = [[0, 1, 1], [1, 2, 2], [0, 2, 3], [2, 3, 4], [1, 3, 5]]
  mst_weight, mst_edges = kruskals(4, edges)
  assert mst_weight == 7
  assert mst_edges == [(0, 1, 1), (1, 2, 2), (2, 3, 4)]
  print(f"MST weight: {mst_weight}, edges: {mst_edges}")
