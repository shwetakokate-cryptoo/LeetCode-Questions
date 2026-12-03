
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo(graph, indegree, nodes):
            degree = indegree[:]
            q = deque(x for x in nodes if degree[x] == 0)
            order = []

            while q:
                u = q.popleft()
                order.append(u)

                for v in graph[u]:
                    degree[v] -= 1
                    if degree[v] == 0:
                        q.append(v)

            return order if len(order) == len(nodes) else []

        groups = [[] for _ in range(m)]

        for i in range(n):
            groups[group[i]].append(i)

        group_order = topo(group_graph, group_indegree, list(range(m)))

        if not group_order:
            return []

        answer = []

        for g in group_order:
            if not groups[g]:
                continue

            order = topo(item_graph, item_indegree, groups[g])

            if not order:
                return []

            answer.extend(order)

        return answer
