
class Solution:
    def matchReplacement(self, s, sub, mappings):
        allowed = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                a = sub[j]
                b = s[i + j]

                if a != b and not allowed[ord(a)][ord(b)]:
                    match = False
                    break

            if match:
                return True

        return False
