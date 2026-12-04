from typing import List


class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        rows = len(mat)
        cols = len(mat[0])
        left, right = 0, cols - 1

        while left <= right:
            mid = left + (right - left) // 2

            # Find the row with the maximum element in the middle column
            max_row = 0
            for r in range(1, rows):
                if mat[r][mid] > mat[max_row][mid]:
                    max_row = r

            curr = mat[max_row][mid]
            left_val = mat[max_row][mid - 1] if mid - 1 >= 0 else -1
            right_val = mat[max_row][mid + 1] if mid + 1 < cols else -1

            if curr > left_val and curr > right_val:
                return [max_row, mid]
            elif right_val > curr:
                left = mid + 1
            else:
                right = mid - 1

        return [-1, -1]