#!/usr/bin/env python3
"""
LeetCode 56: Merge Intervals

Given an array of intervals where intervals[i] = [start_i, end_i], merge all
overlapping intervals, and return an array of the non-overlapping intervals
that cover all the intervals in the input.
"""


def merge_intervals(intervals):
  intervals = sorted(intervals, key=lambda x: x[0])
  results = []

  for start, end in intervals:
    if len(results) == 0 or results[-1][1] < start:
      results.append([start, end])

    else:
      results[-1][1] = max(results[-1][1], end)

  return results


if __name__ == "__main__":
  x = [[1, 3], [2, 6], [8, 10], [15, 18]]
  print(merge_intervals(x))
