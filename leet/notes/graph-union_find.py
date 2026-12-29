#!/usr/bin/env python3
r"""
Union Find
==========

Think of Union-Find (also known as a Disjoint Set Union or DSU) as a way to
keep track of "who belongs to which group" in a room full of people. It's a
data structure that excels at handling two specific questions very quickly:

1. Union: Can you merge these two groups into one?
2. Find: Which group does this specific person belong to?


How it Works
------------

Every group is stored as a tree, where each node points to its parent. The root
points to itself, and represents the whole group. All trees fit in a single
array, ``parents[x]`` is the parent of x.

- ``find(x)`` follows the parents up to the root. Two nodes are in the same
  group if they have the same root.
- ``union(x, y)`` finds both roots, and makes one of them the parent of the
  other. It returns 1 if two groups were merged, or 0 if x and y were already
  in the same group.

The example below starts with 9 nodes, each in its own group::

    union(0, 2)   {0, 2}
    union(1, 4)   {0, 2} {1, 4}
    union(1, 5)   {0, 2} {1, 4, 5}
    union(2, 3)   {0, 2, 3} {1, 4, 5}
    union(2, 7)   {0, 2, 3, 7} {1, 4, 5}
    union(4, 8)   {0, 2, 3, 7} {1, 4, 5, 8}
    union(5, 8)   returns 0, 5 and 8 are already connected

This results in three trees, node 6 is still on its own::

        0           1         6
      / | \       / | \
     2  3  7     4  5  8

    index:    0  1  2  3  4  5  6  7  8
    parents:  0  1  0  0  1  1  6  0  1


Keeping the Trees Flat
----------------------

``find()`` is slow if the trees are deep. In the worst case a tree is a linked
list, and finding the root takes O(n) time. Two improvements prevent this:

- Union by size: make the root of the larger group the parent of the smaller
  one, so that the depth grows as little as possible. Here ``rank`` stores the
  number of nodes in the group, and is only valid for roots.
- Path compression: after finding the root, point every node on the way
  directly to it, so that the next ``find()`` is faster.


Path Compression Example
------------------------

::

    # parent array: { 1:2, 2:3, 3:4, 4:4 }
    find(parent, 1)

The calls stack up *before* any assignments happen::

    find(1)  -> parent[1] != 1, so calls find(2)
      find(2)  -> parent[2] != 2, so calls find(3)
        find(3)  -> parent[3] != 3, so calls find(4)
          find(4)  -> parent[4] == 4, BASE CASE, returns 4

Now the stack **unwinds**, and this is where compression happens::

        find(3): parent[3] = 4  <- 3 now points to root
                 returns 4
      find(2): parent[2] = 4    <- 2 now points to root
               returns 4
    find(1): parent[1] = 4      <- 1 now points to root
             returns 4

The key insight is that ``find(parent, parent[x])`` **returns the root**, so
assigning ``parent[x] = find(...)`` is the same as ``parent[x] = root``. Every
frame on the call stack does this as it unwinds.


Before vs. after
----------------

::

    BEFORE             AFTER
    1 -> 2 -> 3 -> 4   1 -> 4
                       2 -> 4
                       3 -> 4


Complexity
----------

- Find and union: O(log n) in the worst case, but almost O(1) on average over
  many operations when both improvements are used
- Space: O(n)


Applications
------------

- Detecting loops in an undirected graph: if both nodes of an edge are already
  in the same group, the edge creates a loop
- Kruskal's algorithm for the minimum spanning tree
- Counting connected components: start with n groups, and subtract 1 for each
  union that returns 1
- Merging things that belong together, such as accounts that share an email

Groups can only be merged, not split up again. If edges are not added over
time, DFS or BFS can find the connected components as well.
"""

class UnionFind:
  def __init__(self, n):
    self.parents = [i for i in range(n)]
    self.rank = [1] * n

  def find(self, x):
    if self.parents[x] != x:
      self.parents[x] = self.find(self.parents[x])
    return self.parents[x]

  def union(self, x, y):
    root1 = self.find(x)
    root2 = self.find(y)

    if root1 == root2:
      return 0

    if self.rank[root1] < self.rank[root2]:
      self.parents[root1] = root2
      self.rank[root2] += self.rank[root1]
    else:
      self.parents[root2] = root1
      self.rank[root1] += self.rank[root2]

    return 1


if __name__ == "__main__":
  uf = UnionFind(9)

  uf.union(0, 2)
  uf.union(1, 4)
  uf.union(1, 5)
  uf.union(2, 3)
  uf.union(2, 7)
  uf.union(4, 8)
  uf.union(5, 8)
