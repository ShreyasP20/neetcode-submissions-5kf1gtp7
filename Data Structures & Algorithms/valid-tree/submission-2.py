class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return True
        
        adj = { i:[ ] for i in range(n)}

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        visit = set()
        # def dfs(i, prev):
        #     if i in visit:
        #         return False
            
        #     visit.add(i)
        #     for j in adj[i]:
        #         if j == prev:
        #             continue
        #         if not dfs(j,i):
        #             return False
        #     return True

        prev = -1
        queue = collections.deque()
        queue.append((0, prev))

        while queue:
            node , prev = queue.popleft()
            if node in visit:
                return False
            
            visit.add(node)


            for j in adj[node]:
                if j == prev:
                    continue
                queue.append((j, node))
        
        if len(visit) == n:
            return True
        
        return False

