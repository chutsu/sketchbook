#!/usr/bin/env python3
r"""
Heap
====

A heap is a complete binary tree that satisfies the heap property. In a
max-heap every node is greater than or equal to its children, so the root is
the largest element. In a min-heap every node is less than or equal to its
children, so the root is the smallest.

A heap is only partially sorted: the root is the smallest (or largest) element,
but there is no order between the left and right child. This makes it cheaper
to maintain than a sorted array, when only the smallest element is needed.

Applications of heaps include:

- Priority queues, such as in Dijkstra's algorithm
- Heap sort
- Finding the k smallest or largest elements
- Merging k sorted lists


Array Layout
------------

This is an array-based min-heap. Complete means that every level is full,
except for the last one, which is filled from left to right. There are no gaps,
so the tree can be stored in an array without any pointers::

            3
          /   \
        10     5
       /  \   /
      17  84 19

    index:  1   2   3   4   5   6
    value:  3  10   5  17  84  19

The root is at index 1 (index 0 holds a sentinel), and for the node at index i:

- Parent: i / 2 (rounded down)
- Left child: 2i
- Right child: 2i + 1

The sentinel is smaller than any other value, so a new smallest element stops
moving up at the root without an extra check.


Insert
------

Add the new value at the end of the array, then swap it with its parent for as
long as it is smaller than the parent. Inserting 4 in the heap above::

    3  10  5  17  84  19  4     add 4 at index 7, its parent is 5
    3  10  4  17  84  19  5     swap with 5, the parent is now 3, done


Build Heap
----------

``min_heap()`` turns an unordered array into a heap. It goes from the last
parent back to the root, and moves each value down by swapping it with its
smaller child until both children are at least as large. The leaves are
skipped, since a single node is already a heap.

This takes O(n) and not O(n log n) time, because most nodes are near the bottom
and only have a short way to move down.


Remove the Smallest Element
---------------------------

This is not implemented here. Take the value at the root, move the last element
to the root and reduce the size by one, then move it down in the same way as
when building the heap.


Time Complexity
---------------

- Get the smallest element: O(1)
- Insert: O(log n)
- Remove the smallest element: O(log n)
- Build heap: O(n)
- Find any other element: O(n)

In practice use ``heapq`` from the standard library, which is a min-heap with
the root at index 0. For a max-heap of numbers, insert the negated values.
"""
import sys


class Heap:
  def __init__(self, capacity):
    self.capacity = capacity
    self.size = 0
    self.heap = [-1 * sys.maxsize] * (self.capacity + 1)
    self.front = 1

  def _parent(self, index):
    return int(index / 2)

  def _left(self, index):
    return 2 * index

  def _right(self, index):
    return (2 * index) + 1

  def _is_leaf(self, index):
    return (index * 2) > self.size

  def _swap(self, src_index, dst_index):
    tmp = self.heap[dst_index]
    self.heap[dst_index] = self.heap[src_index]
    self.heap[src_index] = tmp

  def _heapify(self, index):
    # Pre-check
    if self._is_leaf(index):
      return

    # Find the smaller child (the last parent may not have a right child)
    child = self._left(index)
    right = self._right(index)
    if right <= self.size and self.heap[right] < self.heap[child]:
      child = right

    # Push the value down if it is larger than its smaller child
    if self.heap[index] > self.heap[child]:
      self._swap(index, child)
      self._heapify(child)

  def min_heap(self):
    for index in range(int(self.size / 2), 0, -1):
      self._heapify(index)

  def insert(self, value):
    # Check if capacity is reached
    if self.size >= self.capacity:
      return

    # Add to heap
    self.size += 1
    self.heap[self.size] = value

    # Reorder heap (bubble the min to the top)
    index = self.size
    while self.heap[index] < self.heap[self._parent(index)]:
      self._swap(index, self._parent(index))
      index = self._parent(index)
      print(f"swap {index}, {self._parent(index)}, heap: {self.heap}")


if __name__ == "__main__":
  data = [17, 5, 3, 10, 84, 19, 6, 22, 9]
  heap = Heap(5)
  heap.insert(data[0])
  heap.insert(data[1])
  heap.insert(data[2])
  heap.min_heap()
  # print(heap.heap)
