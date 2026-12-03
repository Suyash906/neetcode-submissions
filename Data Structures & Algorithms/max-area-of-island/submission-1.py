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

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        return self.helper_dfs(grid)
        