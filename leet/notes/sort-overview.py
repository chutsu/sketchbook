#!/usr/bin/env python3
r"""
Sorting
=======

Notes on each sorting algorithm are in their own files:

- Quick sort: sort-quick.py
- Merge sort: sort-merge.py
- Insertion sort: sort-insertion.py
- Selection sort: sort-selection.py
- Bubble sort: sort-bubble.py
- Heap sort: sort-heap.py


Stable Sort
-----------

A stable sort means that the implementation preserves the input order of equal
elements in the sorted output.


Why is Quicksort better than Mergesort most of the time?
--------------------------------------------------------

Quicksort has O(n^2) worst-case runtime and O(n log n) average case runtime.
However, it's superior to merge sort in many scenarios because many factors
influence an algorithm's runtime, and, when taking them all together, quicksort
wins out. Quicksort has O(n^2) worst-case runtime and O(n log n) average case
runtime.  However, it's superior to merge sort in many scenarios because many
factors influence an algorithm's runtime, and, when taking them all together,
quick sort wins out.

In particular, the often-quoted runtime of sorting algorithms refers to the
number of comparisons or the number of swaps necessary to perform to sort the
data. This is indeed a good measure of performance, especially since it's
independent of the underlying hardware design. However, other things - such as
locality of reference (i.e. do we read lots of elements which are probably in
cache?) - also play an important role on current hardware. Quicksort in
particular requires little additional space and exhibits good cache locality,
and this makes it faster than merge sort in many cases.

In addition, it's very easy to avoid quicksort's worst-case run time of O(n^2)
almost entirely by using an appropriate choice of the pivot - such as picking
it at random (this is an excellent strategy).

In practice, many modern implementations of quicksort (in particular
libstdc++'s std::sort) are actually introsort, whose theoretical worst-case is
O(n log n), same as merge sort. It achieves this by limiting the recursion
depth, and switching to a different algorithm (heapsort) once it exceeds log n.


Summary
-------

**Quick sort**: When you don't need a stable sort and average case performance
matters more than worst case performance. A quick sort is O(n log n) on
average, O(n^2) in the worst case. A good implementation uses O(log n)
auxiliary storage in the form of stack space for recursion.

**Merge sort**: When you need a stable, O(n log n) sort, this is about your
only option. The only downsides to it are that it uses O(n) auxiliary space and
has a slightly larger constant than a quick sort. There are some in-place merge
sorts, but AFAIK they are all either not stable or worse than O(n log n). Even
the O(n log n) in place sorts have so much larger a constant than the plain old
merge sort that they're more theoretical curiosities than useful algorithms.

**Heap sort**: When you don't need a stable sort and you care more about worst
case performance than average case performance. It's guaranteed to be O(n log
n), and uses O(1) auxiliary space, meaning that you won't unexpectedly run out
of heap or stack space on very large inputs.

**Introsort**: This is a quick sort that switches to a heap sort after a
certain recursion depth to get around quick sort's O(n^2) worst case. It's
almost always better than a plain old quick sort, since you get the average
case of a quick sort, with guaranteed O(n log n) performance. Probably the only
reason to use a heap sort instead of this is in severely memory constrained
systems where O(log n) stack space is practically significant.

**Insertion sort**: When n is guaranteed to be small, including as the base
case of a quick sort or merge sort. While this is O(n^2), it has a very small
constant and is a stable sort.

**Bubble sort, selection sort**: When you're doing something quick and dirty
and for some reason you can't just use the standard library's sorting
algorithm. The only advantage these have over insertion sort is being slightly
easier to implement.

**non-comparison sorts**: Under some fairly limited conditions it's possible to
break the O(n log n) barrier and sort in O(n). Here are some cases where that's
worth a try:

**Counting sort**: When you are sorting integers with a limited range.

**Radix sort**: When log(n) is significantly larger than K, where K is the
number of radix digits.

**Bucket sort**: When you can guarantee that your input is approximately
uniformly distributed.
"""


if __name__ == "__main__":
  print(__doc__)
