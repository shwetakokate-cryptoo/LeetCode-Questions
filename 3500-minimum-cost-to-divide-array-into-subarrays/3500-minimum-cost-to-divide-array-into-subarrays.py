
class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = float('inf')

            for j in range(i, n):
                current = (
                    prefix_nums[j + 1] *
                    (prefix_cost[j + 1] - prefix_cost[i])
                    + k * (prefix_cost[n] - prefix_cost[i])
                    + dp[j + 1]
                )

                dp[i] = min(dp[i], current)

        return dp[0]
