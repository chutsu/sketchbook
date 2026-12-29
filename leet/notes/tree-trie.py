#!/usr/bin/env python3
r"""
Trie
====

A prefix tree (trie) is a tree-based data structure used to efficiently store
and retrieve strings by breaking them into characters and sharing common
prefixes. Each node represents a single character, and paths from the root to a
node spell out prefixes or full words; typically, nodes also store a flag
indicating whether a complete word ends there.

A trie with the words "app", "apple", "bat" and "bad", where * marks the end of
a word::

        root
       /    \
      a      b
      |      |
      p      a
      |     / \
      p*   t*  d*
      |
      l
      |
      e*

"app" and "apple" share the nodes of their common prefix. The end-of-word flag
is what tells the word "app" apart from "ap", which is only a prefix.


How it Works
------------

To insert a word, you traverse (or create) nodes for each character in
sequence, and to search, you follow the same path, checking the end-of-word
marker if needed.

This structure allows fast operations - O(L) time for insert and lookup, where
L is the length of the word - making tries especially useful for tasks like
autocomplete, spell checking, and dictionary lookups.

In this implementation the character is not stored in the node itself. Every
node has a dictionary ``children`` that maps the next character to its node.

- ``insert()``: walk down the tree and create the nodes that are missing, then
  set ``is_word`` on the last one
- ``search()``: walk down the tree, return false if a node is missing,
  otherwise return ``is_word`` of the last node
- ``starts_with()``: the same as ``search()``, but it is enough that all of the
  nodes exist

For the trie above:

- ``search("app")`` is true, and ``search("ap")`` is false
- ``starts_with("ap")`` is true, and ``starts_with("cat")`` is false

To get all words with a given prefix (autocomplete), walk down to the last node
of the prefix, then collect every word below it with a depth-first search.


Complexity
----------

- Insert, search and prefix lookup: O(L) time, no matter how many words are
  stored
- Space: O(total number of characters) in the worst case, when no words share a
  prefix


Trie or Hash Set?
-----------------

A hash set also looks up a word in O(L) time on average, since it has to hash
the whole word, and it is usually faster and uses less memory in practice. Use
a trie when prefixes matter:

- Finding all words that start with a prefix
- Going through the words in alphabetical order
- Searching for many words at once, such as in a grid of letters, where a
  branch can be abandoned as soon as no word starts with it
"""

class TrieNode:
  def __init__(self, is_word=False):
    self.is_word = is_word
    self.children = {}


class Trie:
  def __init__(self):
    self.root = TrieNode()

  def insert(self, word):
    node = self.root
    for c in word:
      if c not in node.children:
        node.children[c] = TrieNode()
      node = node.children[c]
    node.is_word = True

  def search(self, word):
    node = self.root
    for c in word:
      if c not in node.children:
        return False
      node = node.children[c]
    return node.is_word

  def starts_with(self, word):
    node = self.root
    for c in word:
      if c not in node.children:
        return False
      node = node.children[c]
    return True


if __name__ == "__main__":
  trie = Trie()
  trie.insert("apple")
  trie.insert("app")
  print(trie.search("apple"))
  print(trie.search("ap"))
  print(trie.starts_with("ap"))
