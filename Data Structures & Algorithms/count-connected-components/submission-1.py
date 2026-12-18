class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        connect_comp = [ [] for _ in range(n) ]
        n_graphs = 0


        for edge_s, edge_t in edges: 
            connect_comp[edge_s].append(edge_t)
            connect_comp[edge_t].append(edge_s)

        
        visited_comp = set()

        def check_connected_comps(comp):

            comp_que = collections.deque([comp])
            
            while comp_que:
                c_comp = comp_que.popleft()
                visited_comp.add(c_comp)
                for j in connect_comp[c_comp]:
                    if j not in visited_comp:
                        visited_comp.add(j)
                        comp_que.append(j)
            

        for  i in range(n):
            if i not in visited_comp:
                n_graphs += 1
                check_connected_comps(i)
        
        return n_graphs