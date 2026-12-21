
from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1, s2):

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == len(s1) and j == len(s2):
                return diff == 0

            if i < len(s1) and s1[i].isdigit():
                num = 0
                k = i

                while k < len(s1) and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                    k += 1

            if j < len(s2) and s2[j].isdigit():
                num = 0
                k = j

                while k < len(s2) and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                    k += 1

            if diff > 0:
                if j < len(s2) and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            elif diff < 0:
                if i < len(s1) and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            else:
                if i < len(s1) and j < len(s2):
                    if s1[i].isalpha() and s2[j].isalpha():
                        if s1[i] == s2[j]:
                            return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
