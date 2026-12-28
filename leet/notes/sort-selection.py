#!/usr/bin/env python3
r"""
Selection Sort
==============

- Not Stable
- Space complexity: O(1) extra space
- Time complexity: O(n^2)
- Not Adaptive

**Procedure**

1. At each iteration find the smallest entry (the "key") in the unsorted
   portion of the array.
2. Swap the "key" with the i-th entry

**Algorithm**

::

    func selection_sort(list)
        max = length(list) - 1

        for i from 0 to max
            key = list[i]
            keyj = i

            for j from i+1 to max
                if list[j] < key
                    key = list[j]
                    keyj = j

            list[keyj] = list[i]
            list[i] = key

        return list
    end func

From the comparisons presented here, one might conclude that selection should
never be used. It does not adapt to the data in any way, so its runtime is
always quadratic.

However, selection sort has the property of minimizing the number of swaps. In
applications where the cost of swapping items is high, selection sort very well
may be the algorithm of choice.
"""


def selection_sort(array):
  N = len(array)
  for s in range(N):
    min_idx = s
    for i in range(s + 1, N):
      if array[i] < array[min_idx]:
        min_idx = i

    tmp = array[s]
    array[s] = array[min_idx]
    array[min_idx] = tmp


if __name__ == "__main__":
  a = [7, 2, 1, 6]
  selection_sort(a)
  print(a)
