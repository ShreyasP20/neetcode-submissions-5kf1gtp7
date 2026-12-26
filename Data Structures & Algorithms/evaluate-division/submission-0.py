from typing import List
from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(list)
        result = []

        for(a,b), value in zip(equations, values):
            graph[a].append((b, value))
            graph[b].append((a, 1/value))
        

        def bfs(source, target):

            if source not in graph:
                return -1.0
            if target not in graph:
                return -1.0

            queue = deque([(source, 1.0)])
            visited = {source}

            while queue: 
                current, product = queue.popleft()
                if current == target:
                    return product


                for neighbour, weight in graph[current]:
                    if neighbour in visited: 
                        continue
                    
                    visited.add(neighbour)
                    queue.append((neighbour, product*weight))
            

            return -1.0

        for source, target in queries:
            result.append(bfs(source, target))
        
        return result

            