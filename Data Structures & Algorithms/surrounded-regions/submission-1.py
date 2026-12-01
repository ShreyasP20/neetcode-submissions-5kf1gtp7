class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        coord_of_O = []
        
        for j in range(cols):
            if board[0][j] == "O":
                coord_of_O.append([0,j])

        for k in range(cols):
            if board[rows-1][k] == "O":
                coord_of_O.append([rows-1,k])
        
        for l in range(1, rows):
            if board[l][0] == "O":
                if [l,0] not in coord_of_O:
                    coord_of_O.append([l,0])
        
        for m in range(rows):
            if board[m][cols-1] == "O":
                if [m, cols-1] not in coord_of_O:
                    coord_of_O.append([m,cols-1])

        marked_O = set()
        directions = [[1,0], [-1,0], [0,1], [0,-1]]


        def mark_O_bfs(r,c):
            mark_que = collections.deque()
            marked_O.add((r,c))
            mark_que.append((r,c))
            board[r][c] = "."
            while mark_que:
                row, col = mark_que.popleft()
                for i_off, j_off in directions:
                    r = i_off + row
                    c = j_off + col
                    if (r in range(rows)) and (c in range(cols)) and (board[r][c] == "O") and ((r,c) not in marked_O):
                        board[r][c] = "."
                        marked_O.add((r,c))
                        mark_que.append((r,c))
                
                


        for r,c in coord_of_O:
            mark_O_bfs(r,c)
        
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == "O":
                    board[row][col] = "X"
                if board[row][col] == ".":
                    board[row][col] = "O"


        
