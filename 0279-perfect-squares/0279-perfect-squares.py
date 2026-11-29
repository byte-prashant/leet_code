import math

class Solution:
    def numSquares(self, n: int) -> int:

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        sqrs = [i * i for i in range(1, math.isqrt(n) + 1)]

        for target in range(1, n + 1):
            for nums in sqrs:

                if target < nums:
                    break

                dp[target] = min(
                    dp[target],
                    dp[target - nums] + 1
                )

        return dp[n]