#!/usr/bin/env python3
"""
LeetCode 2: Add Two Numbers

You are given two non-empty linked lists representing two non-negative
integers. The digits are stored in reverse order, and each of their nodes
contains a single digit. Add the two numbers and return the sum as a linked
list.

You may assume the two numbers do not contain any leading zero, except the
number 0 itself.

-------------------------------------------------------------------------------

Example 1:

Input:

  l1 = [2,4,3], l2 = [5,6,4]

Output:

  [7,0,8]

Explanation:

  342 + 465 = 807.

-------------------------------------------------------------------------------

Example 2:

Input:

  l1 = [0], l2 = [0]

Output:

  [0]

-------------------------------------------------------------------------------

Example 3:

Input:

  l1 = [9,9,9,9,9,9,9],
  l2 = [9,9,9,9]

Output:

  [8,9,9,9,0,0,0,1]
"""

class ListNode:
  def __init__(self, val, next_node=None):
    self.val = val
    self.next = next_node


def add_two_numbers(l1, l2):
  dummy = ListNode(0)
  node = dummy
  carry = 0

  while l1 or l2 or carry:
    total = carry
    if l1:
      total += l1.val
      l1 = l1.next
    if l2:
      total += l2.val
      l2 = l2.next

    carry, digit = divmod(total, 10)
    node.next = ListNode(digit)
    node = node.next

  return dummy.next


def form_linked_list(nums):
  head = None
  for num in reversed(nums):
    head = ListNode(num, head)
  return head


def extract_values(head):
  results = []
  while head:
    results.append(head.val)
    head = head.next
  return results


if __name__ == "__main__":
  l1 = form_linked_list([2, 4, 3])
  l2 = form_linked_list([5, 6, 4])
  assert extract_values(add_two_numbers(l1, l2)) == [7, 0, 8]

  l1 = form_linked_list([0])
  l2 = form_linked_list([0])
  assert extract_values(add_two_numbers(l1, l2)) == [0]

  l1 = form_linked_list([9, 9, 9, 9, 9, 9, 9])
  l2 = form_linked_list([9, 9, 9, 9])
  expected = [8, 9, 9, 9, 0, 0, 0, 1]
  assert extract_values(add_two_numbers(l1, l2)) == expected
