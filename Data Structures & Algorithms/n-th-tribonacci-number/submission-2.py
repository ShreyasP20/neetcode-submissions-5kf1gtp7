class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        trib_seq = [0] * (n+1)
        trib_seq[1] = 1
        trib_seq[2] = 1

        for i in range(3, n+1):
            trib_seq[i] = trib_seq[i-1] + trib_seq[i-2] + trib_seq[i-3]

        return trib_seq[-1]  
