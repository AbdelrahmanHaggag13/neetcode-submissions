class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        w = [0] * (n + 1)
        w[1] = 1
        w[2] = 2
        for i in range(3, n + 1):
            w[i] = w[i - 1] + w[i - 2]
        return w[n]