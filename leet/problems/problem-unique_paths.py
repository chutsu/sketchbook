#!/usr/bin/env python3
"""
LeetCode 62: Unique Paths

There is a robot on an m x n grid, initially located at the top-left corner.
The robot tries to move to the bottom-right corner, and can only move either
down or right at any point in time.

Given the two integers m and n, return the number of possible unique paths that
the robot can take to reach the bottom-right corner.
"""


def unique_paths(m, n):
  # There is one way to reach any cell in the first row
  row = [1] * n

  # Every other cell is reached from above or from the left
  for _ in range(1, m):
    for j in range(1, n):
      row[j] += row[j - 1]

  return row[-1]


if __name__ == "__main__":
  m = 3
  n = 7
  expected_result = 28
  result = unique_paths(m, n)
  assert(result == expected_result)

  assert unique_paths(16, 16) == 155117520
