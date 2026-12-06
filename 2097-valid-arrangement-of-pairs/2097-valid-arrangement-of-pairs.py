class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        mp = defaultdict(list)
        indegree = Counter()
        outdegree = Counter()
        nodes = set()
        for u, v in pairs:
            mp[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1
            nodes.add(u)
            nodes.add(v)
        start_node = pairs[0][0]
        for node in nodes:
            if outdegree[node] - indegree[node] == 1:
                start_node = node
                break
        stack = [start_node]
        path = []
        while stack:
            val = stack[-1]
            if mp[val]:
                next_node = mp[val].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
        path.reverse()
        result = []
        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])
        return result