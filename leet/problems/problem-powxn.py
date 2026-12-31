#!/usr/bin/env python3
"""
LeetCode 50: Pow(x, n)

Implement pow(x, n), which calculates x raised to the power n (i.e., x^n).
"""

def myPow(x, n):
  if n == 0:
    return 1
  elif n == 1:
    return x
  elif n == -1:
    return 1.0 / x

  half = myPow(x, n // 2)
  return half * half * myPow(x, n % 2)

if __name__ == "__main__":
  assert myPow(2, 10) == 1024
  assert myPow(2, -2) == 0.25
  assert myPow(1.0, 2**31 - 1) == 1.0
