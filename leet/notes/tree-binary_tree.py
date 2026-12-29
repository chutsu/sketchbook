#!/usr/bin/env python3
r"""
Binary Tree
===========

A binary tree is a tree where each node has at most two children, left and
right. The examples below use this tree::

        A
       / \
      B   C
         / \
        D   E
       /
      F

- Root: the node at the top, it has no parent (A)
- Leaf: a node without children (B, E, F)
- Depth of a tree: here the number of nodes from the root to a leaf, the
  maximum depth is 4 (A, C, D, F) and the minimum depth is 2 (A, B)
- Balanced: the depths of the left and right subtrees of every node differ by
  at most one, so the depth is O(log n). In the worst case every node has only
  one child, the tree is then a linked list with a depth of O(n).


Traversal
---------

Depth-first search (DFS) follows one branch down to a leaf before moving on to
the next. The order depends on when a node is visited relative to its children:

- Pre-order (node, left, right): A, B, C, D, F, E
- In-order (left, node, right): B, A, F, D, C, E
- Post-order (left, right, node): B, F, D, E, C, A

Breadth-first search (BFS) visits the tree level by level:

- Level-order: A, B, C, D, E, F

``tree_dfs_recursive()`` and ``tree_dfs_iterative()`` are pre-order, the other
two orders are ``tree_dfs_inorder()`` and ``tree_dfs_postorder()``. Recursive
versions use the call stack and the iterative version uses its own stack, while
BFS uses a queue. Every traversal visits each node once. DFS needs memory for
the depth of the tree, and BFS for its widest level.

When to use which:

- Pre-order: copy a tree, since parents are visited before their children
- In-order: get the values of a binary search tree in sorted order
- Post-order: when a node needs the results of its children first, such as the
  depth of a tree
- Level-order: find the node closest to the root


Maximum and Minimum Depth
-------------------------

The maximum depth is one more than the deeper of the two subtrees::

    max_depth(node) = 1 + max(max_depth(left), max_depth(right))

The minimum depth is the distance to the nearest leaf. It is not enough to swap
max for min, because a missing child has a depth of 0 but is not a leaf. If a
node has only one child, only that side counts.


Inverting a Tree
----------------

Inverting mirrors a tree by swapping the left and right child of every node.
The recursive version changes the tree in-place, the iterative version leaves
it as it is and returns a new tree.


Binary Search Tree (BST)
------------------------

In a binary search tree all values in the left subtree of a node are smaller
than the node, and all values in the right subtree are larger. Each comparison
rules out one subtree, so a search takes O(log n) time if the tree is balanced,
and O(n) in the worst case.

A balanced BST can be built from a sorted array by using the middle element as
the root, then doing the same with the left and right halves for its subtrees.
"""
import numpy as np


class TreeNode:
  def __init__(self, value, left=None, right=None):
    self.value = value
    self.left = left
    self.right = right


class Tree:
  def __init__(self, root=None):
    self.root = root


def tree_dfs_recursive(node):
  if node.value is None:
    return

  print(node.value)

  if node.left:
    tree_dfs_recursive(node.left)

  if node.right:
    tree_dfs_recursive(node.right)


def tree_dfs_inorder(node):
  if node is None:
    return

  tree_dfs_inorder(node.left)
  print(node.value)
  tree_dfs_inorder(node.right)


def tree_dfs_postorder(node):
  if node is None:
    return

  tree_dfs_postorder(node.left)
  tree_dfs_postorder(node.right)
  print(node.value)


def tree_bfs_iterative(tree):
  queue = []
  queue.append(tree.root)

  while len(queue):
    node = queue.pop(0)
    print(node.value)

    if node.left:
      queue.append(node.left)
    if node.right:
      queue.append(node.right)


def tree_dfs_iterative(tree):
  stack = []
  stack.append(tree.root)

  while len(stack):
    node = stack.pop()

    print(node.value)

    # Note: to make the iterative DFS output the same as the recurisve DFS we
    # have swapped the order of which child node to be added to the stack
    # first. This, however, is not a requirement.
    if node.right:
      stack.append(node.right)

    if node.left:
      stack.append(node.left)


def tree_max_depth(node):
  if node is None:
    return 0

  return 1 + max(tree_max_depth(node.left), tree_max_depth(node.right))


def tree_min_depth(node):
  if node is None:
    return 0

  # With a missing child, the nearest leaf can only be on the other side
  if node.left is None:
    return 1 + tree_min_depth(node.right)
  if node.right is None:
    return 1 + tree_min_depth(node.left)

  return 1 + min(tree_min_depth(node.left), tree_min_depth(node.right))


def invert_binary_tree_iterative(root):
  new_root = TreeNode(root.value)

  queue = [root]
  queue_new = [new_root]
  while len(queue):
    n = queue.pop(0)
    nn = queue_new.pop(0)

    if n.left:
      nn.right = TreeNode(n.left.value)
      queue.append(n.left)
      queue_new.append(nn.right)

    if n.right:
      nn.left = TreeNode(n.right.value)
      queue.append(n.right)
      queue_new.append(nn.left)

  return new_root


def invert_binary_tree_recursive(root):
  if root is None:
    return root

  invert_binary_tree_recursive(root.left)
  invert_binary_tree_recursive(root.right)

  tmp = root.left
  root.left = root.right
  root.right = tmp

  return root


def build_bst(arr):
  if not arr:
    return None

  N = len(arr)
  if N == 1:
    return TreeNode(arr[0], None, None)

  else:
    mid = int(len(arr) / 2)
    mid_node = TreeNode(arr[mid], None, None)
    mid_node.left = build_bst(arr[0:mid])
    mid_node.right = build_bst(arr[mid + 1:N])
    return mid_node


if __name__ == "__main__":
  # Tree:
  #        A
  #       / \
  #      B   C
  #         / \
  #        D   E
  #       /
  #       F
  F = TreeNode("F")
  D = TreeNode("D", F)
  E = TreeNode("E")
  C = TreeNode("C", D, E)
  B = TreeNode("B")
  A = TreeNode("A", B, C)
  t = Tree(A)

  # tree_dfs_recursive(A)
  # tree_dfs_inorder(A)
  # tree_dfs_postorder(A)
  # tree_bfs_iterative(t)
  # tree_dfs_iterative(t)
  # print(f"Max depth: {tree_max_depth(A)}")
  # print(f"Min depth: {tree_min_depth(A)}")
