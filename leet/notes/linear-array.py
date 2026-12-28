#!/usr/bin/env python3
r"""
Array
=====

An array stores its elements next to each other in memory, so any element can
be read or written by its index in O(1) time.

These notes show how to insert into an array by hand:

- Append to the end: O(1) amortized, nothing has to move
- Prepend to the start: O(n), every element shifts right by one
- Insert at an index: O(n), every element from that index on shifts right by
  one

When shifting, work from the end of the array backwards, so that no element is
overwritten before it has been moved.
"""


if __name__ == "__main__":
  # Append to end of array
  arr = [None] * 6
  for i in range(len(arr)):
    arr[i] = i
  print(arr)

  # Prepend at the start of array
  arr = [i for i in range(6)]
  # -- Create space for new element
  arr.append(None)
  # -- Shift everything to the right by one
  for i in range(len(arr) - 1, 0, -1):
    arr[i] = arr[i - 1]
  # -- Prepend new value
  arr[0] = 99
  print(arr)

  # Insert anywhere
  insert_idx = 3
  insert_val = 8
  arr = [i for i in range(6)]
  # -- Create space for new element
  arr.append(None)
  # -- Shift
  for i in range(len(arr) - 1, insert_idx, -1):
    arr[i] = arr[i - 1]
  # -- Insert
  arr[insert_idx] = insert_val
  print(arr)
