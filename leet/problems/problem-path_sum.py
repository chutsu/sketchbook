#!/usr/bin/env python3
"""
LeetCode 112: Path Sum

Given the root of a binary tree and an integer target_sum, determine if the
tree has a root-to-leaf path such that adding up all the values along the path
equals target_sum.

A leaf is a node with no children.
"""


class TreeNode:
  def __init__(self, val, left=None, right=None):
    self.val = val
    self.left = left
    self.right = right


def dfs(node, target_sum, target_paths, path):
  if node is None:
    return

  # Leaf node?
  if node.left is None and node.right is None:
    # Sum path
    s = 0
    for node in path:
      s += node.val

    # Add to target paths
    if s == target_sum:
      target_paths.append(path)

    return

  # Traverse left paths
  if node.left:
    dfs(node.left, target_sum, target_paths, path + [node.left])

  # Traverse right paths
  if node.right:
    dfs(node.right, target_sum, target_paths, path + [node.right])


def has_path_sum(root, target_sum):
  target_paths = []
  dfs(root, target_sum, target_paths, [root])
  return len(target_paths) > 0


if __name__ == "__main__":
  # Tree:
  #       5
  #      / \
  #     4   8
  #    /   / \
  #   11  13  4
  #  / \
  # 7   2
  n11 = TreeNode(11, TreeNode(7), TreeNode(2))
  n4 = TreeNode(4, n11)
  n8 = TreeNode(8, TreeNode(13), TreeNode(4))
  root = TreeNode(5, n4, n8)

  assert has_path_sum(root, 22) is True
  assert has_path_sum(root, 5) is False
  assert has_path_sum(None, 0) is False
