#!/usr/bin/env python3
"""
LeetCode 80: Remove Duplicates from Sorted Array II

Given an integer array nums sorted in non-decreasing order, remove some
duplicates in-place such that each unique element appears at most twice. The
relative order of the elements should be kept the same.

Since it is impossible to change the length of the array in some languages, you
must instead have the result be placed in the first part of the array nums.
More formally, if there are k elements after removing the duplicates, then the
first k elements of nums should hold the final result. It does not matter what
you leave beyond the first k elements.

Return k after placing the final result in the first k slots of nums.

Do not allocate extra space for another array. You must do this by modifying
the input array in-place with O(1) extra memory.
"""


def remove_duplicates(nums):
  index = 0
  for v in nums:
    # Keep v unless the last two kept values are both v
    if index < 2 or nums[index - 2] != v:
      nums[index] = v
      index += 1

  return index


if __name__ == "__main__":
  nums = [1, 1, 1, 2, 2, 3]
  k = remove_duplicates(nums)
  assert nums[:k] == [1, 1, 2, 2, 3]

  nums = [0, 0, 1, 1, 1, 1, 2, 3, 3]
  k = remove_duplicates(nums)
  assert nums[:k] == [0, 0, 1, 1, 2, 3, 3]
