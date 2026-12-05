class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        m, n = len(heights), len(heights[0])
        

        start, end = 0, 0

        res_pacific_ocean = set()
        res_alantic_ocean = set()

        for i in range(n):
            res_pacific_ocean.add((0, i))
            res_alantic_ocean.add((m-1, i))

        for i in range(m):
            res_pacific_ocean.add((i, 0))
            res_alantic_ocean.add((i, n-1))

        alantic_ocean_adjacent = deque(list(res_alantic_ocean))
        pacific_ocean_adjacent = deque(list(res_pacific_ocean))

    
        visited = res_pacific_ocean    

        while pacific_ocean_adjacent:
            curr_len = len(pacific_ocean_adjacent)
            for _ in range(curr_len):
                i, j  = pacific_ocean_adjacent.popleft()
                for x, y in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    nx, ny = i + x, j + y
                    if 0 <= nx < m and 0 <= ny < n and (nx,ny) not in res_pacific_ocean and heights[nx][ny] >= heights[i][j]:
                        res_pacific_ocean.add((nx, ny))
                        visited.add((nx, ny))
                        pacific_ocean_adjacent.append((nx, ny))

        
        visited = res_alantic_ocean

        while alantic_ocean_adjacent:
            curr_len = len(alantic_ocean_adjacent)
            for _ in range(curr_len):
                i, j  = alantic_ocean_adjacent.popleft()
                for x, y in [(1, 0), (0, 1),(-1, 0), (0, -1)]:
                    nx, ny = i + x, j + y
                    if 0 <= nx < m and 0 <= ny < n and (nx, ny) not in res_alantic_ocean and heights[nx][ny] >= heights[i][j]:
                        res_alantic_ocean.add((nx, ny))
                        visited.add((nx, ny))
                        alantic_ocean_adjacent.append((nx, ny))


        return list(res_pacific_ocean & res_alantic_ocean)
