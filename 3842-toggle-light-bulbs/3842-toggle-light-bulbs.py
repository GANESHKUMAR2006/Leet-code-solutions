class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n=len(bulbs)
        from collections import defaultdict
        mp=defaultdict(int)
        for i in range(n):
            mp[bulbs[i]]+=1
        ans=[]
        for val in set(bulbs):
            if mp[val]%2==1:
                ans.append(val)
        return sorted(ans)
            