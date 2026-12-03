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

    def helper_union_find(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[False for _ in range(n)] for _ in range(m)]
        size = [1 for _ in range(m*n)]
        count = sum(cell == 1 for row in grid for cell in row)
        if count == 0:
            return 0
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        max_area = 0

        parents = [i for i in range(m*n)]

        def index(r, c):
            return r * m + c

        def find(x):
            if parents[x] != x:
                parents[x] = find(parents[x])
            return parents[x]

        def union(x, y):
            nonlocal count
            fx, fy = find(x), find(y)

            if fx == fy:
                return
            
            if size[fx] >= size[fy]:
                size[fx] += size[fy]
                parents[fy] = fx
            else:
                size[fy] += size[fx]
                parents[fx] = fy
            
            count -= 1
            
            

        def node_size(x):
            return size(find(x))

        
        for i, row in enumerate(grid):
            for j, col in enumerate(row):
                if col == 1:
                    # Down neighbor: (r + 1, c)
                    if i + 1 < m and grid[i + 1][j] == 1:
                        union(i * n + j, (i + 1) * n + j)

                    # Right neighbor: (r, c + 1)
                    if j + 1 < n and grid[i][j + 1] == 1:
                        union(i * n + j, i * n + j + 1)


        return max(size)




    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        return self.helper_union_find(grid)
        