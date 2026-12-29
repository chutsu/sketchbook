#!/usr/bin/env python3
r"""
Kahn's Algorithm
================

Kahn's Algorithm is a method for producing a topological sort of a Directed
Acyclic Graph (DAG) by iteratively removing nodes with an indegree of zero. It
starts by placing all nodes that have no incoming edges into a queue; as each
node is removed and added to the sorted list, the algorithm "deletes" its
outgoing edges, updating the indegrees of its neighbors. Any neighbor whose
indegree drops to zero is then added to the queue. If all nodes are processed,
the sort is complete; if any nodes remain, the graph contains a cycle, making a
topological ordering impossible.

In a topological order every node comes before the nodes that it points to. For
example, if an edge from 0 to 1 means that 0 has to be done before 1, then a
topological order is a valid order to do all of the tasks in.


How it Works
------------

1. Count the incoming edges (indegree) of every node.
2. Add all nodes with an indegree of zero to the queue, nothing has to come
   before them.
3. Remove a node from the queue and add it to the order. Lower the indegree of
   each node it points to by one, and add those that reach zero to the queue.
4. Repeat step 3 until the queue is empty.
5. If the order contains all nodes it is complete, otherwise there is a cycle.

For the graph in the example below::

    0 -> 1 -> 3 -> 4
    |--> 2 ---^

    remove   indegree of 0, 1, 2, 3, 4   queue after
             0, 1, 1, 2, 1               0
    0        0, 0, 0, 2, 1               1, 2
    1        0, 0, 0, 1, 1               2
    2        0, 0, 0, 0, 1               3
    3        0, 0, 0, 0, 0               4
    4        0, 0, 0, 0, 0               (empty)

The nodes are removed in the order 0, 1, 2, 3, 4. A graph can have more than
one topological order, 0, 2, 1, 3, 4 is also valid here.


Why it Detects Cycles
---------------------

In a cycle every node has an incoming edge from another node in the cycle, so
none of them can be the first to reach an indegree of zero. They are never
added to the queue, and are missing from the order.


Complexity
----------

- Time: O(V + E), every node and every edge is handled once
- Space: O(V + E) for the graph, the indegrees and the queue


Applications
------------

- Order of tasks that depend on each other, such as build systems, package
  installs or course schedules
- Detecting cycles in a directed graph

A topological order can also be found with DFS, by adding each node to the
order after all the nodes it points to, then reversing the order.
"""
from collections import defaultdict


def kahn(dependencies, num_nodes):
  # Build the graph and calculate in-degrees
  adj_list = defaultdict(list)
  in_degree = defaultdict(int)
  for prereq, src in dependencies:
    adj_list[prereq].append(src)
    in_degree[src] += 1

  # Add all nodes with in-degree 0 to the queue
  queue = []
  for i in range(num_nodes):
    if in_degree[i] == 0:
      queue.append(i)

  # Traverse graph (starting nodes with 0 deps)
  topo_order = []
  while queue:
    u = queue.pop(0)
    topo_order.append(u)

    for v in adj_list[u]:
      in_degree[v] -= 1
      if in_degree[v] == 0:
        queue.append(v)

  # Check for cycles
  if len(topo_order) == num_nodes:
    return topo_order

  return [] # Detected cycle


if __name__ == "__main__":
  # 5 nodes: 0, 1, 2, 3, 4
  # Edges: (0->1), (0->2), (1->3), (2->3), (3->4)
  # 0 -> 1 -> 3 -> 4
  # |--> 2 ---^
  num_nodes = 5
  dependencies = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
  topo_order = kahn(dependencies, num_nodes)
  print(topo_order)
