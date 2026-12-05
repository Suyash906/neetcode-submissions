class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        def capture(x, y):
            if x < 0 or x >= m or y < 0 or y >= n or board[x][y] != 'O':
                return
            
            board[x][y] = 'T'

            for i, j in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                nx, ny = x + i, y + j
                capture(nx, ny)


        for i in range(n):
            if board[0][i] == 'O':
                capture(0, i)

        for i in range(n):
            if board[m-1][i] == 'O':
                capture(m-1, i)

        for i in range(m):
            if board[i][0] == 'O':
                capture(i, 0)

        for i in range(m):
            if board[i][n-1] == 'O':
                capture(i, n-1)


        for i, row in enumerate(board):
            for j, col in enumerate(row):
                if col == 'O':
                    board[i][j] = 'X'
                elif col == 'T':
                    board[i][j] = 'O'

        