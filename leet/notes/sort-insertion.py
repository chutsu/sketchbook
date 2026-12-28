#!/usr/bin/env python3
"""
# Insertion Sort

- Stable
- Time complexity: O(n^2) comparisons and swaps
- Space complexity: O(1) extra space
- Adaptive: O(n) time when nearly sorted
- Very low overhead

**Procedure**

    1. Iterate through the array, starting from the second element:

        1. Note the element at this index.
        2. Walk back through the previous elements until you find a smaller
           element (or the beginning of the array), moving each element up by
           one.
        3. Insert the noted element at this point.

**Algorithm**

    for i from 1 to N
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key
            a[j+1] = a[j]
            j = j - 1

        a[j+1] = key


Although it is one of the elementary sorting algorithms with O(n^2) worst-case
time, insertion sort is the algorithm of choice either when the data is nearly
sorted (because it is adaptive) or when the problem size is small (because it
has low overhead).

For these reasons, and because it is also stable, insertion sort is often used
as the recursive base case (when the problem size is small) for higher overhead
divide-and-conquer sorting algorithms, such as merge sort or quick sort.
"""


def insertion_sort(array):
  N = len(array)
  for i in range(1, N):
    a = array[i]
    j = i - 1

    while j >= 0 and a < array[j]:
      array[j + 1] = array[j]
      j -= 1

    array[j + 1] = a

  return array


if __name__ == "__main__":
  a = [7, 2, 1, 6]
  insertion_sort(a)
  print(a)
