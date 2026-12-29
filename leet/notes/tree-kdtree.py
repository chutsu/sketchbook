#!/usr/bin/env python3
r"""
KD Tree
=======

A k-d tree is a space partitioning data structure for organizing points in a
k-dimensional space. It is a binary tree where every node holds a point, and
splits the space in two along one axis. It is mostly used to find the nearest
neighbour of a point without comparing it to all the others.


Structure
---------

The splitting axis changes with every level: x at the root, y at the next
level, then x again and so on (``axis = depth % k``). Points with a smaller
value on that axis go to the left, and points with a larger value to the right.
Points with an equal value can be on either side.

For the points (2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)::

                (7, 2)              split on x
               /      \
          (5, 4)      (9, 6)        split on y
          /    \      /
      (2, 3) (4, 7) (8, 1)          split on x


Construction
------------

Sort the points along the current axis, use the middle point as the node, then
do the same with the points before and after it for the left and right
subtrees. Using the middle point keeps the tree balanced.

The time complexity of constructing a k-d tree from N points is:

- Python's timsort at every level of the k-d tree is O(N log N) time

- The construction recursively to the left and right subtrees, where each
  time the list of points is halved::

    2 * O(0.5 N log 0.5 N)

  which is less than O(N log N), so therefore *at each level* it is still
  O(N log N)

- Because the list of points is halved at each level, there are O(log N)
  levels in the k-d tree

As a result the overall time complexity of constructing the k-d tree is
O(N (log N)^2).


Nearest Neighbour Search
------------------------

1. Go down the tree from the root, at each node choose the side of the split
   that the query point is on. Keep track of the closest point so far.
2. On the way back up, check whether the other side could hold a closer point.
   This is only possible if the distance from the query point to the splitting
   line is smaller than the distance to the closest point so far.
3. If so search the other side as well, otherwise skip that whole subtree.

Skipping subtrees is what makes the search fast. The distances here are squared
to avoid the square root, which does not change which point is the closest.

- Average case: O(log N), for points that are spread out randomly
- Worst case: O(N), when no subtree can be skipped

In high dimensions few subtrees can be skipped, and the search is not much
better than brute force. As a rule of thumb N should be much larger than 2^k.


Insertion
---------

Go down the tree in the same way as for a search, and add the point as a new
leaf. This does not rebalance the tree, so it can become deep and slow after
many insertions, in which case it should be rebuilt.
"""
import numpy as np


def squared_euclidean_distance(x, y):
  r"""Compute the squared Euclidean distance between point x and y."""
  pt_a = np.array(x)
  pt_b = np.array(y)
  dx = pt_a[0] - pt_b[0]
  dy = pt_a[1] - pt_b[1]
  return dx * dx + dy * dy


def brute_force_nearest_neighbour(query_points, ref_points):
  r""" Brute Force Nearest-Neighbour """
  neighbours = {}

  for query_pt in query_points:
    min_neighbour = ref_points[0]
    min_dist = squared_euclidean_distance(query_pt, ref_points[0])

    for ref_pt in ref_points[1:]:
      sed = squared_euclidean_distance(ref_pt, query_pt)
      if sed < min_dist:
        min_neighbour = ref_pt
        min_dist = sed

    neighbours[query_pt] = min_neighbour

  return neighbours


class Node:
  r""" Binary Node """
  def __init__(self, point=None, left=None, right=None):
    self.point = point
    self.left = left
    self.right = right


class NearestNeighbour:
  r""" Nearest Neighbour """
  def __init__(self, point=None, distance=None):
    self.point = point
    self.distance = distance

  def __str__(self):
    return f"point: {self.point}, distance: {self.distance}"


def _kdtree_build(k, points, depth):
  if len(points) == 0:
    return None

  points.sort(key=lambda x : x[depth % k])
  middle = int(len(points) / 2)

  return Node(
      point=points[middle],
      left=_kdtree_build(
          k,
          points[:middle],
          depth + 1,
      ),
      right=_kdtree_build(
          k,
          points[middle + 1:],
          depth + 1,
      ),
  )


def kdtree(points):
  r""" Construct a k-d tree """
  k = len(points[0])
  return _kdtree_build(k, list(points), depth=0)


def kdtree_insert(tree, point, depth):
  k = len(point)
  axis = depth % k

  if tree is None:
    return Node(point)

  if point[axis] < tree.point[axis]:
    tree.left = kdtree_insert(tree.left, point, depth + 1)
  else:
    tree.right = kdtree_insert(tree.right, point, depth + 1)

  return tree


def _kdtree_search(k, node, point, depth, nn):
  if node is None:
    return

  # Keep track of nearest neighbour
  dist = squared_euclidean_distance(node.point, point)
  if dist < nn.distance:
    nn.point = node.point
    nn.distance = dist

  # Choose the next subtree to visit
  axis = depth % k
  next_node = None
  opposite_node = None
  if point[axis] < node.point[axis]:
    next_node = node.left
    opposite_node = node.right
  else:
    next_node = node.right
    opposite_node = node.left

  # Recursively search
  _kdtree_search(k, next_node, point, depth + 1, nn)

  # Check if the other subtree may contain a closer point. The distance to the
  # splitting line is squared, since nn.distance is a squared distance.
  if (point[axis] - node.point[axis])**2 < nn.distance:
    _kdtree_search(k, opposite_node, point, depth + 1, nn)


def find_nearest_neighbour_kdtree(root, point):
  r""" Find the nearest neighbour in a k-d tree for a given point """
  k = len(point)
  depth = 0
  init_point = root.point
  init_dist = squared_euclidean_distance(root.point, point)
  nn = NearestNeighbour(init_point, init_dist)
  _kdtree_search(k, root, point, depth, nn)
  return nn.point


def print_tree(root):
  queue = [root]
  while len(queue):
    n = queue.pop(0)
    print(n.point)
    if n.left:
      queue.append(n.left)
    if n.right:
      queue.append(n.right)


if __name__ == "__main__":
  # x = (3, 4)
  # y = (4, 9)
  # squared_euclidean_distance(x, y)

  # Get the nearest neighbour from the query point's perspective
  # This approach uses a brute force method which is O(n^2) runtime
  # ref_points = [(1, 2), (3, 2), (4, 1), (3, 5)]
  # query_points = [(3, 4), (5, 1), (7, 3), (8, 9), (10, 1), (3, 3)]
  # neighbours = brute_force_nearest_neighbour(query_points, ref_points)
  # import pprint
  # pprint.pprint(neighbours)

  # Build KD Tree
  ref_points = [[1, 2], [3, 2], [4, 1], [3, 5]]
  query_points = [[3, 4], [5, 1], [7, 3], [8, 9], [10, 1], [3, 3]]
  tree = kdtree(ref_points)
  nn_point = find_nearest_neighbour_kdtree(tree, (8, 9))
  print(nn_point)

  # from matplotlib.pylab import plt
  # ref_points = np.array(ref_points)
  # query_points = np.array(query_points)
  # plt.plot(ref_points[:, 0], ref_points[:, 1], ".")
  # plt.plot(query_points[:, 0], query_points[:, 1], ".")
  # plt.show()
