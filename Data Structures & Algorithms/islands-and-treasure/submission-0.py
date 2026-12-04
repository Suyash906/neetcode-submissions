from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])
        treasures_list = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 0]

        queue = deque()

        for  i, j in treasures_list:
            queue.append((i, j, 0))

        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while queue:
            curr_len = len(queue)
            for _ in range(curr_len):
                i, j, distance = queue.popleft()

            
                for x, y in dirs:
                    nx, ny = x + i, y + j
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] > 0 and distance + 1 < grid[nx][ny]:
                        grid[nx][ny] = distance + 1
                        queue.append((nx, ny, distance + 1)) 
        