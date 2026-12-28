#!/usr/bin/env python3
r"""
Bubble Sort
===========

- Stable
- Space complexity: O(1) extra space
- Time complexity: O(n^2) comparisons and swaps
- Adaptive: O(n) when nearly sorted

**Algorithm**

::

    func bubblesort(var a as array)
        for i from 1 to N
            for j from 0 to N - 1
            if a[j] > a[j + 1]
                swap(a[j], a[j + 1])
    end func

At each step, if two adjacent elements of a list are not in order, they will be
swapped. Thus, smaller elements will "bubble" to the front, (or bigger elements
will be "bubbled" to the back, depending on implementation) and hence the name

Bubble sort has many of the same properties as insertion sort, but has slightly
higher overhead. In the case of nearly sorted data, bubble sort takes O(n)
time, but requires at least 2 passes through the data, whereas insertion sort
requires something more like 1 pass).
"""


def bubble_sort(array):
  N = len(array)
  for i in range(N):
    for j in range(0, N - i - 1):
      if array[j] > array[j + 1]:
        tmp = array[j]
        array[j] = array[j + 1]
        array[j + 1] = tmp


if __name__ == "__main__":
  a = [7, 2, 1, 6]
  bubble_sort(a)
  print(a)
