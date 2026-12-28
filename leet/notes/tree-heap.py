#!/usr/bin/env python3
r"""
Heap
====

A heap is a complete binary tree that satisfies the heap property. In a
max-heap every node is greater than or equal to its children, so the root is
the largest element. In a min-heap every node is less than or equal to its
children, so the root is the smallest.

This is an array-based min-heap. The root is at index 1 (index 0 holds a
sentinel), and for the node at index i:

- Parent: i / 2 (rounded down)
- Left child: 2i
- Right child: 2i + 1

Time complexity:

- Insert: O(log n)
- Build heap: O(n)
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
