from typing import List


class Solution:

  def sortArray(self, nums: List[int]) -> List[int]:
    n = len(nums)

    def sift_down(start: int, end: int) -> None:
      root = start
      while True:
        left = 2 * root + 1
        if left > end:
          break

        largest = root
        if nums[left] > nums[largest]:
          largest = left

        right = left + 1
        if right <= end and nums[right] > nums[largest]:
          largest = right

        if largest == root:
          break

        nums[root], nums[largest] = nums[largest], nums[root]
        root = largest

    # Build max-heap bottom-up in O(n) time
    for i in range((n // 2) - 1, -1, -1):
      sift_down(i, n - 1)

    # Extract max elements to the back in O(n log n) time
    for end in range(n - 1, 0, -1):
      nums[0], nums[end] = nums[end], nums[0]
      sift_down(0, end - 1)

    return nums