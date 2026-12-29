#!/usr/bin/env python3
r"""
Fenwick Tree
============

A Fenwick Tree, also known as a Binary Indexed Tree (BIT), is a data structure
that provides efficient methods for cumulative frequency tables. It allows both
point updates and prefix sum queries to be performed in O(log n) time, where n
is the number of elements in the array. This efficiency makes Fenwick Trees
particularly useful for problems involving cumulative frequency tables and
dynamic cumulative sums.

Without it, one of the two operations is slow:

- Plain array: update O(1), prefix sum O(n)
- Array of prefix sums: update O(n), prefix sum O(1)
- Fenwick tree: update O(log n), prefix sum O(log n)

The tree is stored in an array of n + 1 elements, so it uses O(n) space.


How it Works
------------

Every number is a sum of powers of two, for example 7 = 4 + 2 + 1. In the same
way the sum of the first 7 elements can be split into a block of 4, a block of
2 and a block of 1. A Fenwick tree stores the sums of such blocks.

The tree uses 1-based indices, index 0 is unused. ``tree[i]`` stores the sum of
the last ``i & (-i)`` elements up to and including element i, where
``i & (-i)`` is the lowest set bit of i::

    i   binary   i & (-i)   tree[i] is the sum of
    1   0001     1          1
    2   0010     2          1 to 2
    3   0011     1          3
    4   0100     4          1 to 4
    5   0101     1          5
    6   0110     2          5 to 6
    7   0111     1          7
    8   1000     8          1 to 8


Query
-----

To get the sum of the first i elements, add ``tree[i]``, then remove the lowest
set bit of i to jump to the block before it, until i is 0. For the first 7
elements::

    i = 7 (0111): add tree[7], the sum of 7
    i = 6 (0110): add tree[6], the sum of 5 to 6
    i = 4 (0100): add tree[4], the sum of 1 to 4
    i = 0: done

The sum of a range is the difference of two prefix sums::

    sum(left to right) = query(right) - query(left - 1)


Update
------

To add delta to element i, add it to ``tree[i]``, then add the lowest set bit
to i to jump to the next larger block that contains the element, until i is
larger than n. For element 3 with n = 8::

    i = 3 (0011): update tree[3], the sum of 3
    i = 4 (0100): update tree[4], the sum of 1 to 4
    i = 8 (1000): update tree[8], the sum of 1 to 8
    i = 16: done

A query removes one bit of i per step, and an update moves the lowest set bit
up by at least one position per step, so both take O(log n) steps.


Notes
-----

- The functions below take 0-based indices and add 1 to convert them.
- ``update()`` adds delta to an element. To set an element to a new value, use
  ``delta = new - old``.
- ``range_query()`` includes both left and right.
- Building the tree with n updates takes O(n log n) time.
- Range sums work because addition can be undone by subtraction. This is not
  the case for min and max, use a segment tree for those.


Reference
---------

https://www.youtube.com/watch?v=CWDQJGaN1gY
"""


class FenwickTree:
  def __init__(self, n):
    self.size = n
    self.tree = [0] * (n + 1)

  def update(self, i, delta):
    i += 1
    while i <= self.size:
      self.tree[i] += delta
      i += i & (-i)

  def query(self, i):
    i += 1
    s = 0
    while i > 0:
      s += self.tree[i]
      i -= i & (-i)
    return s

  def range_query(self, left, right):
    return self.query(right) - self.query(left - 1)


if __name__ == "__main__":
  arr = [5, 2, 9, -3, 5, 20, 10, -7]
  ftree = FenwickTree(8)
  for i, val in enumerate(arr):
    ftree.update(i, val)

  print(arr)
  print(ftree.tree)
  print(ftree.query(1))
  print(ftree.query(2))
  print(ftree.range_query(1, 2))
