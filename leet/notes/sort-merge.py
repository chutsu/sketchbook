#!/usr/bin/env python3
"""
Merge Sort
==========

- Stable
- Space complexity: Arrays: O(n) Linked-List: O(log n)
- Time complexity: O(n log n)

**Algorithm**

::

    # split in half
    m = n / 2

    # recursive sorts
    sort a[1..m]
    sort a[m+1..n]

    # merge sorted sub-arrays using temp array
    b = copy of a[1..m]
    i = 1, j = m+1, k = 1
    while i <= m and j <= n,
        a[k++] = (a[j] < b[i]) ? a[j++] : b[i++]
        invariant: a[1..k] in final position

    while i <= m,
        a[k++] = b[i++]
        invariant: a[1..k] in final position

Given two separate lists A and B, construct a list C by repeatedly comparing
the least value of A to the least value of B, removing the lesser value, and
appending it onto C. When one list is exhausted, append the remaining items in
the other list onto C in order.  The list C is then also a sorted list.

If you work this out by hand a few times, you'll see that it's correct. For
example::

    A = 1, 3
    B = 2, 4
    C = min(min(A), min(B)) = 1

    A = 3
    B = 2, 4
    C = 1 min(min(A), min(B)) = 2

    A = 3
    B = 4
    C = 1, 2 min(min(A), min(B)) = 3

    A =
    B = 4
    C = 1, 2, 3

Now A is exhausted, so extend C with the remaining values from B::

    C = 1, 2, 3, 4
"""
