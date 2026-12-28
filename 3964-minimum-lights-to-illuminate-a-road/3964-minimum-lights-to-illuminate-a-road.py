
class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * n

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1

                if right + 1 < n:
                    diff[right + 1] -= 1

        active = 0
        count = 0
        ans = 0

        for x in diff:
            active += x

            if active == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3

        return ans
