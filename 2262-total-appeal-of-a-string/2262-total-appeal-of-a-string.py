
class Solution:
    def appealSum(self, s):
        last = {}
        total = 0
        ans = 0

        for i, ch in enumerate(s):
            total += i - last.get(ch, -1)
            ans += total
            last[ch] = i

        return ans
