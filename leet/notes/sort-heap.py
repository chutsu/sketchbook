#!/usr/bin/env python3
"""
# Heap Sort

- Not stable
- Space complexity: O(1) extra space
- Time complexity: O(n log n)
- Not really adaptive

**Algorithm**

    Heapify(A as array, i as int)
        left = 2i
        right = 2i+1

        # check if left is bigger than parent
        if (left <= n) and (A[left] > A[i])
            max = left
        else
            max = i

        # check if right is bigger than parent
        if (right<=n) and (A[right] > A[max])
            max = right

        # swap parent with new max
        if (max != i)
            swap(A[i], A[max])
            Heapify(A, max)

    BuildHeap(A as array)
        n = elements_in(A)
        for i = floor(n/2) to 1
            Heapify(A,i)

    Heapsort(A as array)
        BuildHeap(A)
        for i = n to 1
            swap(A[1], A[i])
            n = n - 1
            Heapify(A, 1)


**Procedure**

    1. Build a heap with the sorting array, using recursive insertion
    2. Iterate to extract n times the maximum or minimum element in heap and
       heapify the heap.
    3. The extracted elements from a sorted subsequence.

Heap sort is simple to implement, performs an O(n log n) in-place sort, but is
not stable. It can be thought of as an improved selection sort: like that
algorithm, it divides its input into a sorted and an unsorted region, and it
iteratively shrinks the unsorted region by extracting the smallest element and
moving that to the sorted region. The improvement consists of the use of a heap
data structure rather than a linear-time search to find the minimum.

Although somewhat slower in practice on most machines than a well-implemented
quicksort, it has the advantage of a more favorable worst-case O(n log n)
runtime.  Heapsort is an in-place algorithm, but it is not a stable sort.
"""
