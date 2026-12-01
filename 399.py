class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        graph = {}

        for i in range(len(equations)):
            a, b = equations[i]
            val = values[i]

            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []

            graph[a].append((b, val))
            graph[b].append((a, 1 / val))

        def dfs(start, end, visited):
            if start not in graph or end not in graph:
                return -1.0

            if start == end:
                return 1.0

            visited.add(start)

            for nei, val in graph[start]:
                if nei not in visited:
                    result = dfs(nei, end, visited)

                    if result != -1.0:
                        return val * result

            return -1.0

        answer = []

        for a, b in queries:
            answer.append(dfs(a, b, set()))

        return answer
