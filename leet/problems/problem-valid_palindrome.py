#!/usr/bin/env python3
"""
LeetCode 125: Valid Palindrome

A phrase is a palindrome if, after converting all uppercase letters into
lowercase letters and removing all non-alphanumeric characters, it reads the
same forward and backward.

Given a string s, return true if it is a palindrome, or false otherwise.
"""


def valid_palindrome(s):
  string = ""
  for i in s:
    if i.isalnum() is True:
      string += i.lower()

  return string == string[::-1]


if __name__ == "__main__":
  s = "A man, a plan, a canal: Panama"
  assert (valid_palindrome(s) is True)

  s = "race a car"
  assert (valid_palindrome(s) is False)

  s = " "
  assert (valid_palindrome(s) is True)
