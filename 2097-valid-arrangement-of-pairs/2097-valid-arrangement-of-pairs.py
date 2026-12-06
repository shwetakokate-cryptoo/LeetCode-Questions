
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        result = []
        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
