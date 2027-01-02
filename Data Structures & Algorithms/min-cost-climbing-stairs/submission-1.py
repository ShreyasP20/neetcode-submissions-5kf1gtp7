class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cost_stairs = [0] * (n+1)

        for i in range(2, n+1):
            cost_stairs[i] = min(cost_stairs[i-2] + cost[i-2], cost_stairs[i-1] + cost[i-1])
        
        return cost_stairs[-1]