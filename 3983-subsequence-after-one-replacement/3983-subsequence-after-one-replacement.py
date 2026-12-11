
class Solution:
    def canMakeSubsequence(self, s, t):
        a = b = 0

        for c in t:
            if b < len(s) and s[b] == c:
                b += 1

            b = max(b, a + 1)

            if a < len(s) and s[a] == c:
                a += 1

        return b >= len(s)
