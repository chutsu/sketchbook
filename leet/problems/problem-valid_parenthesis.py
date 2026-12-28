#!/usr/bin/env python3
"""
LeetCode 20: Valid Parentheses

Given a string s containing just the characters '(', ')', '{', '}', '[' and
']', determine if the input string is valid.

An input string is valid if:

- Open brackets are closed by the same type of brackets.
- Open brackets are closed in the correct order.
- Every close bracket has a corresponding open bracket of the same type.
"""


def valid_parenthesis(s):
  symbols = {"(": ")", "[": "]", "{": "}"}

  stack = []
  for x in s:
    if len(stack) and symbols.get(stack[-1]) == x:
      stack.pop()
    else:
      stack.append(x)

  return len(stack) == 0


if __name__ == "__main__":
  s = "()"
  assert (valid_parenthesis(s) is True)

  s = "()[]{}"
  assert (valid_parenthesis(s) is True)

  s = "(]"
  assert (valid_parenthesis(s) is False)
