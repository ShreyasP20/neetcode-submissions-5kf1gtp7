class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1

        rows,cols = len(grid), len(grid[0])
        rotten_queue = collections.deque()
        minute = 0
        fresh = 0 
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    rotten_queue.append((i, j))
                if grid[i][j] == 1:
                    fresh += 1

        directions = [[1,0],[-1,0], [0,1], [0,-1]]
        
        while rotten_queue and fresh > 0:
            for _ in range(len(rotten_queue)):
                rotten_row, rotten_col = rotten_queue.popleft()
                for dr,dc in directions:
                    r = rotten_row + dr
                    c = rotten_col + dc
                    if (r in range(rows)) and (c in range(cols)) and (grid[r][c] == 1):
                        grid[r][c] = 2
                        rotten_queue.append((r,c))
                        fresh -= 1

            minute += 1
        
        return minute if fresh == 0 else -1
        