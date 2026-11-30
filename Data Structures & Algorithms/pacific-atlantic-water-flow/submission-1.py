from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific_queue = deque()
        pacific_seen = set()

        atlantic_queue = deque()
        atlantic_seen = set()


        m,n = len(heights), len(heights[0])

        for j in range(n):
            pacific_queue.append((0,j))
            pacific_seen.add((0,j))

        
        for l in range(1, m):
            pacific_queue.append((l,0))
            pacific_seen.add((l,0))
        
        for k in range(m):
            atlantic_queue.append((k,n-1))
            atlantic_seen.add((k,n-1))

        for o in range(n-1):
            atlantic_queue.append((m-1,o))
            atlantic_seen.add((m-1,o))

        directions = [[1,0], [-1,0], [0,-1],[0,1]]
        def get_coords(que,seen):
            coords = set()
            while que:
                i, j = que.popleft()
                coords.add((i,j))
                for i_off, j_off in directions:
                    r, c = i+i_off, j+j_off
                    if (r in range(m)) and (c in range(n)) and heights[r][c] >= heights[i][j] and(r,c) not in seen:
                        coords.add((r,c))
                        que.append((r,c))
                        seen.add((r,c))

            return coords


        p_coords = get_coords(pacific_queue, pacific_seen)
        a_coords = get_coords(atlantic_queue, atlantic_seen)

        return list(p_coords.intersection(a_coords))
        





