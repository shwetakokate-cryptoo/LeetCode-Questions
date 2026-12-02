
class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            pa = find(a)
            pb = find(b)

            if pa != pb:
                parent[pa] = pb

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i, ch in enumerate(s):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(ch)

        for chars in groups.values():
            chars.sort(reverse=True)

        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)
