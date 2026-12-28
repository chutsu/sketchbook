#!/usr/bin/env python3
r"""
Sparse Vector
=============

A sparse vector is a vector where most of the elements are zero. It can be
stored compactly as a dictionary that maps each index to its value.

To compute the dot product of two sparse vectors, loop over the vector with
fewer stored elements and look up each index in the other one. Only indices
stored in both vectors contribute to the result.
"""


class SparseVector:
  def __init__(self, nums):
    self.data = {}
    for i, val in enumerate(nums):
      if val != 0:
        self.data[i] = val

  def dotProduct(self, vec):
    s = 0

    if len(self.data) < len(vec.data):
      for i, val in self.data.items():
        if i in vec.data:
          s += vec.data[i] * self.data[i]

    else:
      for i, val in vec.data.items():
        if i in self.data:
          s += vec.data[i] * self.data[i]

    return s


if __name__ == "__main__":
  nums1 = [1, 0, 0, 2, 3]
  nums2 = [0, 3, 0, 4, 0]
  v1 = SparseVector(nums1)
  v2 = SparseVector(nums2)
  assert v1.dotProduct(v2) == 8
