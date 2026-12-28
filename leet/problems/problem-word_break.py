#!/usr/bin/env python3
"""
LeetCode 139: Word Break

Given a string s and a dictionary of strings word_dict, return true if s can be
segmented into a space-separated sequence of one or more dictionary words.

The same word in the dictionary may be reused multiple times.
"""


def dfs(s, word_set, memo):
  if s in memo:
    return memo[s]

  if s in word_set:
    return True

  for i in range(1, len(s)):
    prefix = s[:i]
    if prefix in word_set and dfs(s[i:], word_set, memo):
      memo[s] = True
      return True

  memo[s] = False
  return False


def word_break(s, word_dict):
  memo = {}
  word_set = set(word_dict)
  return dfs(s, word_set, memo)


if __name__ == "__main__":
  assert word_break("leetcode", ["leet", "code"]) is True
  assert word_break("applepenapple", ["apple", "pen"]) is True
  assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
