class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        rank = [0] * len(s)
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(a, b):
            rootA = find(a)
            rootB = find(b)
            if rootA == rootB:
                return
            if rank[rootA] < rank[rootB]:
                parent[rootA] = rootB
            elif rank[rootA] > rank[rootB]:
                parent[rootB] = rootA
            else:
                parent[rootB] = rootA
                rank[rootA] += 1
        for a, b in pairs:
            union(a, b)
        groups = {}
        for i in range(len(s)):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(i)
        result = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, ch in zip(indices, chars):
                result[i] = ch
        return "".join(result)