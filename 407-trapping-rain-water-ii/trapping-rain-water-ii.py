import heapq
from typing import List


class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        if not heightMap or len(heightMap) < 3 or len(heightMap[0]) < 3:
            return 0

        rows, cols = len(heightMap), len(heightMap[0])
        visited = [[False] * cols for _ in range(rows)]
        heap = []

        # Push all boundary cells into the min-heap
        for r in range(rows):
            for c in (0, cols - 1):
                if not visited[r][c]:
                    visited[r][c] = True
                    heapq.heappush(heap, (heightMap[r][c], r, c))

        for c in range(cols):
            for r in (0, rows - 1):
                if not visited[r][c]:
                    visited[r][c] = True
                    heapq.heappush(heap, (heightMap[r][c], r, c))

        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        water_level = 0
        trapped = 0

        while heap:
            height, r, c = heapq.heappop(heap)
            water_level = max(water_level, height)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    visited[nr][nc] = True
                    nh = heightMap[nr][nc]
                    if nh < water_level:
                        trapped += water_level - nh
                    heapq.heappush(heap, (max(nh, water_level), nr, nc))

        return trapped