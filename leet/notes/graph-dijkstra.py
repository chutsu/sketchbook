#!/usr/bin/env python3
r"""
Dijkstra's algorithm
====================

Dijkstra's algorithm finds the shortest path from a given source node to every
other node. It can be used to find the shortest path to a specific destination
node, by terminating the algorithm after determining the shortest path to that
node.

The edges can have different weights, but none of them can be negative. If all
edges have the same weight, BFS finds the shortest path with less work.


How it Works
------------

1. Set the distance of the start node to 0, and of all other nodes to infinity.
   Add the start node to a priority queue (min-heap).
2. Remove the node with the smallest distance from the queue. This distance is
   final, no shorter path to that node exists.
3. For each neighbor, check whether going through this node is shorter than the
   best distance so far. If it is, update the distance, remember this node as
   the parent of the neighbor, and add the neighbor to the queue.
4. Repeat from step 2 until the goal is removed from the queue, or the queue is
   empty.
5. Follow the parents back from the goal to the start to get the path.

For the graph in the example below, from A to E::

    A ---4--> B ---1--> E
    |        ^|         ^
    |       / |         |
    |      /  |         |
    2     1   3         1
    |    /    |         |
    |   /     |         |
    v  /      v         |
    C ---5--> D --------+

    remove   updated distances
    A (0)    B = 4, C = 2
    C (2)    B = 3, D = 7
    B (3)    D = 6, E = 4
    B (4)    skipped, B was already reached with 3
    E (4)    goal reached

The shortest path is A, C, B, E with a total cost of 4. The direct edge from A
to B costs 4, but the detour through C only costs 3.


Old Queue Entries
-----------------

``heapq`` cannot change the priority of an entry that is already in the queue.
Instead the node is added again with its new distance, and the old entry stays
behind. When an old entry is removed its distance is larger than the best known
one, so it is skipped.


Why no Negative Weights?
------------------------

Step 2 relies on paths never getting shorter by adding more edges. With a
negative edge, a node that is already final could still be reached by a shorter
path later on. Use the Bellman-Ford algorithm in that case.


Complexity
----------

- Time: O((V + E) log V) with a binary heap
- Space: O(V + E), since old entries stay in the queue


Related Algorithms
------------------

- BFS: all edges have the same weight
- A*: Dijkstra's algorithm with an estimate of the remaining distance, to
  search in the direction of the goal first
- Bellman-Ford: edges can be negative
- Floyd-Warshall: shortest paths between all pairs of nodes
"""
import heapq


def dijkstra(graph, start, goal):
  # Find shortest path
  parent = {node: None for node in graph}
  weights = {node: float('inf') for node in graph}
  weights[start] = 0
  pq = [(0, start)]

  while pq:
    w, u = heapq.heappop(pq)
    if w > weights[u]:
      continue

    if u == goal:
      break

    for v, weight in graph[u].items():
      w_new = w + weight
      if w_new < weights[v]:
        weights[v] = w_new
        parent[v] = u
        heapq.heappush(pq, (w_new, v))

  # Path Reconstruction
  path = []
  curr = goal
  while curr is not None:
    path.append(curr)
    curr = parent[curr]

  path.reverse()
  if path[0] != start:
    return None, float('inf')

  return path, weights[goal]


if __name__ == "__main__":
  # --- Example Usage ---
  graph = {
      'A': {
          'B': 4,
          'C': 2
      },
      'B': {
          'D': 3,
          'E': 1
      },
      'C': {
          'B': 1,
          'D': 5
      },
      'D': {
          'E': 1
      },
      'E': {},
  }

  path, cost = dijkstra(graph, 'A', 'E')
  print(f"Shortest Path: {path} with total cost: {cost}")
  # Output: Shortest Path: ['A', 'C', 'B', 'E'] with total cost: 4
