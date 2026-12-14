
class Solution:
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])

        def count(reverse):
            dp = [row[:] for row in grid]
            ans = 0

            rows = range(m - 1, -1, -1) if reverse else range(m)

            for i in rows:
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        ni = i + 1 if reverse else i - 1

                        if 0 <= ni < m:
                            dp[i][j] = 1 + min(
                                dp[ni][j - 1],
                                dp[ni][j],
                                dp[ni][j + 1]
                            )

                        ans += dp[i][j] - 1

            return ans

        return count(False) + count(True)
