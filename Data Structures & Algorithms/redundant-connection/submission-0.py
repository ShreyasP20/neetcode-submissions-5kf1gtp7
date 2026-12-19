class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(len(edges) + 1)]

        
        def path_exists(s,t):
            visited = set()
            con_que = collections.deque([s])
            visited.add(s)

            while con_que:
                curr = con_que.popleft()

                if curr == t:
                    return True
                
                for n in graph[curr]:
                    if n not in visited:
                        visited.add(n)
                        con_que.append(n)

            return False

        for s,t in edges:
            if path_exists(s,t):
                return [s,t]

            graph[s].append(t)
            graph[t].append(s)
        
        return []
