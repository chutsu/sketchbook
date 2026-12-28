#!/usr/bin/env python3
r"""
Linked List
===========

A linked list is a sequence of nodes where each node stores a value and a
reference to the next node. Inserting or removing after a known node takes O(1)
time, but finding an element takes O(n) because the list has to be walked from
the head.

These notes cover:

- Removing all nodes with a target value. A dummy node in front of the head
  means that removing the head is not a special case.
- Detecting a loop with Floyd's tortoise and hare: one pointer moves one step
  at a time and the other moves two, so they meet if there is a loop.
- Finding where a loop starts: after the two pointers meet, move one pointer
  from the head and one from the meeting point, one step at a time. They meet
  at the start of the loop.
- Reversing a list in-place by pointing each node at the previous one.

All of these take O(n) time and O(1) extra space.
"""


class ListNode:
  def __init__(self, value=None, next_node=None):
    self.value = value
    self.next = next_node

  def __str__(self):
    return str(self.value)

  def __repr__(self):
    return str(self.value)


def remove_target(head, target):
  if head is None:
    return head

  tmp = ListNode()
  tmp.next = head
  node = tmp

  while node.next:
    if node.next.value == target:
      node.next = node.next.next
    else:
      node = node.next

  return tmp.next


def has_loop(head):
  tortoise = head
  hare = head

  while hare is not None and hare.next is not None:
    tortoise = tortoise.next
    hare = hare.next.next
    if tortoise == hare:
      return True

  return False


def get_loop_start(head):
  tortoise = head
  hare = head

  # Check if there's a loop
  while hare is not None and hare.next is not None:
    tortoise = tortoise.next
    hare = hare.next.next
    if tortoise == hare:
      break

  # No loop
  if hare is None or hare.next is None:
    return None

  # Find where the loop starts
  n1 = head
  n2 = hare
  while n1 is not n2:
    n1 = n1.next
    n2 = n2.next
  return n2


def reverse_list(head):
  curr = head
  prev = None

  while curr:
    next_node = curr.next
    curr.next = prev

    prev = curr
    curr = next_node

  return prev


def print_list(head):
  node = head
  while node:
    print(f"{node.value} ", end="")
    node = node.next
  print()


if __name__ == "__main__":
  node_list = [1, 2, 6, 3, 4, 5, 6]
  head = ListNode(node_list[0], None)
  node = head
  for i, num in enumerate(node_list[1:]):
    node.next = ListNode(num)
    node = node.next

  print_list(head)
  remove_target(head, 6)
  print_list(head)
