from typing import List
from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        @cache
        def dfs(i):

            if i >= len(cost):
                return 0
            

            one_step =  dfs(i+1)
            two_step =  dfs(i+2)

            return cost[i] + min(one_step, two_step)
        
        start_zero = dfs(0)
        start_one = dfs(1)

        return min(start_zero, start_one)
