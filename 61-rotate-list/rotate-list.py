from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

  def rotateRight(
      self, head: Optional[ListNode], k: int
  ) -> Optional[ListNode]:
    if not head or not head.next or k == 0:
      return head

    # 1. Compute length and locate the tail
    length = 1
    tail = head
    while tail.next:
      tail = tail.next
      length += 1

    # 2. Reduce k modulo length
    k %= length
    if k == 0:
      return head

    # 3. Make it circular, move to new_tail, and break the cycle
    tail.next = head
    steps_to_new_tail = length - k - 1
    new_tail = head
    for _ in range(steps_to_new_tail):
      new_tail = new_tail.next

    new_head = new_tail.next
    new_tail.next = None
    return new_head
        