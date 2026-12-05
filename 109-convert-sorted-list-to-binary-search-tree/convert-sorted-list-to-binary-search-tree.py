from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

  def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
    length = 0
    node = head
    while node:
      length += 1
      node = node.next

    curr = head

    def build(left: int, right: int) -> Optional[TreeNode]:
      nonlocal curr
      if left > right:
        return None

      mid = (left + right) // 2

      left_subtree = build(left, mid - 1)

      root = TreeNode(curr.val)
      curr = curr.next

      root.left = left_subtree
      root.right = build(mid + 1, right)
      return root

    return build(0, length - 1)