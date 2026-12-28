#!/usr/bin/env python3
"""
LeetCode 311: Sparse Matrix Multiplication

Given two sparse matrices A of size m x k and B of size k x n, return the
result of A x B. You may assume that multiplication is always possible.
"""
import numpy as np


if __name__ == "__main__":
  A = np.array([[1.0, 0.0, 0.0], [-1.0, 0.0, 3.0]])
  B = np.array([[7.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]])

  A = np.random.rand(3, 10)
  B = np.random.rand(10, 2)

  # print(A)
  # print(B)
  print(A @ B)

  Am, An = A.shape
  Bm, Bn = B.shape
  Cm, Cn = Am, Bn

  C = np.zeros((Am, Bn))
  for i in range(Am):
    for j in range(An):
      for k in range(Bn):
        C[i, k] += A[i, j] * B[j, k]

  print(C)
