from collections import deque
class Solution:
    def helper_dfs(self, grid: List[List[int]]) -> int: 
        m, n = len(grid), len(grid[0])
        visited = [[False for _ in range(n)] for _ in range(m)]

        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        max_area = 0

        def dfs(x, y):
            if x < 0 or x >= m or y < 0 or y >= n or grid[x][y] == 0 or visited[x][y]:
                return 0

            visited[x][y] = True

            res = 1

            for r, c in dirs:
                nx, ny = x + r, y + c
                res += dfs(nx, ny)

            return res

        

        for i, row in enumerate(grid):
            for j, col in enumerate(row):
                if col == 1:
                    max_area = max(max_area, dfs(i, j))
        

        return max_area

    def helper_bfs(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[False for _ in range(n)] for _ in range(m)]

        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        max_area = 0

        def bfs(x, y):
            area = 1
            queue = deque([(x, y)])
            visited[x][y] = True

            while queue:
                curr_len = len(queue)
                for _ in range(curr_len):
                    r, c = queue.popleft()
                    for i, j in dirs:
                        nx, ny = i + r, j + c
                        if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1 and not visited[nx][ny]:
                            area += 1
                            visited[nx][ny] = True
                            queue.append((nx, ny))

            return area

        for i, row in enumerate(grid):
            for j, col in enumerate(row):
                if col == 1:
                    max_area = max(max_area, bfs(i, j))

        return max_area


    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        return self.helper_bfs(grid)
        