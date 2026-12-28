r"""
Sparse Matrix Multiplication
============================

A sparse matrix is a matrix where most of the elements are zero.

To multiply an m x n matrix A with an n x p matrix B, each ``A[i, j]`` is
multiplied with row j of B and added to row i of the result. If ``A[i, j]`` is
zero it contributes nothing, so the whole inner loop can be skipped.

- Time complexity: O(m * n + nnz(A) * p), where nnz(A) is the number of
  non-zero elements in A, compared to O(m * n * p) without skipping
"""
import numpy as np


if __name__ == "__main__":
  A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  B = np.array([[1, 2], [4, 5], [7, 8]])

  res = np.zeros((3, 2))

  for i in range(A.shape[0]):
    for j in range(A.shape[1]):
      if A[i, j] == 0.0:
        continue

      for k in range(B.shape[1]):
        res[i, k] += A[i, j] * B[j, k]

  print(res)
  print(A @ B)
