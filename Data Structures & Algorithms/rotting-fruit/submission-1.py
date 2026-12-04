from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        EMPTY, FRESH, ROTTEN = 0, 1, 2

        queue = deque((i, j, 0) for i in range(m) for j in range(n) if grid[i][j] == ROTTEN)
        
        fresh_count = sum([grid[i][j] for i in range(m) for j in range(n) if grid[i][j] == FRESH])

        dirs = [(0,1), (1,0), (0,-1), (-1,0)]

        while queue:
            curr_len = len(queue)
            for _ in range(curr_len):
                i, j, minutes = queue.popleft()

                for x, y in dirs:
                    nx, ny = i + x, j + y
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == FRESH:
                        grid[nx][ny] = ROTTEN
                        fresh_count -= 1
                        if fresh_count == 0:
                            return minutes + 1
                        queue.append((nx, ny, minutes + 1))

        
        return -1 if fresh_count != 0 else 0