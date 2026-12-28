#!/usr/bin/env python3
r"""
Quick Sort
==========

- Not stable
- Time complexity: Best: O(n log n) Worst: O(n^2)
- Space complexity: Best: O(log n)

**Algorithm**

::

    # choose pivot
    swap a[1, rand(1,n)]

    # 2-way partition
    k = 1
    for i = 2:n, if a[i] < a[1], swap a[++k, i]
    swap a[1,k]
    invariant: a[1 .. k - 1] < a[k] <= a[k + 1 .. n]

    # recursive sorts
    sort a[1 .. k-1]
    sort a[k + 1, n]

**Procedure**

1. Pick a "pivot point". Picking a good pivot point can greatly affect the
   running time.
2. Break the list into two lists: those elements less than the pivot
   element, and those elements greater than the pivot element.
3. Recursively sort each of the smaller lists.
4. Make one big list: the 'smallers' list, the pivot points, and the
   'biggers' list.

Picking a random pivot point will not eliminate the O(n^2) worst-case time, but
it will usually transform the worst case into a less frequently occurring
permutation. In practice, the sorted list usually comes up more often than any
other permutation, so this improvement is often used.

Quick sort with in-place and unstable partitioning uses only constant
additional space before making any recursive call. Quick sort must store a
constant amount of information for each nested recursive call. Since the best
case makes at most O(log n) nested recursive calls, it uses O(log n) space.
However, without Sedgewick's trick to limit the recursive calls, in the worst
case quick sort could make O(n) nested recursive calls and need O(n) auxiliary
space.

Practically speaking, O(log n) memory is nothing. For instance, if you were
to sort 1 billion ints, storing them would require 4 GB, but the stack
would only require about 30 stack frames, at something like 40 bytes, so
about 1200 Bytes in total.

Quick sort is typically faster than merge sort when the data is stored in
memory. However, when the data set is huge and is stored on external devices
such as a hard drive, merge sort is the clear winner in terms of speed. It
minimizes the expensive reads of the external drive and also lends itself well
to parallel computing.
"""
import random


def partition(array, start, end):
  # Move a random pivot to the front
  pivot_idx = random.randrange(start, end)
  array[start], array[pivot_idx] = array[pivot_idx], array[start]
  pivot = array[start]

  # Move elements smaller than the pivot to the left, array[start+1:k+1] holds
  # the ones found so far
  k = start
  for i in range(start + 1, end):
    if array[i] < pivot:
      k += 1
      array[k], array[i] = array[i], array[k]

  # Put the pivot between the two parts, this is its final position
  array[start], array[k] = array[k], array[start]
  return k


def quick_sort(array, start=0, end=None):
  # Sorts array[start:end] in place
  if end is None:
    end = len(array)

  # Recurse into the smaller part and loop over the larger one (Sedgewick's
  # trick), this limits the recursion depth to O(log n)
  while end - start > 1:
    k = partition(array, start, end)
    if k - start < end - (k + 1):
      quick_sort(array, start, k)
      start = k + 1
    else:
      quick_sort(array, k + 1, end)
      end = k


if __name__ == "__main__":
  a = [7, 2, 1, 6]
  quick_sort(a)
  print(a)
