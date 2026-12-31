class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        from collections import defaultdict
        mp = defaultdict(list)
        n = float('-inf')
        for u,v in edges:
            n = max(u,v,n)
            mp[u].append(v)
            mp[v].append(u)
        for val in mp:
            if len(mp[val])==n-1:
                return val
        
        return -1
        
