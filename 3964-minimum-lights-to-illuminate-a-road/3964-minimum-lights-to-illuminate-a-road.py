class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)
        for i,v in enumerate(lights):
            if v>0:
                l=max(0,i-v)
                r=min(n-1,i+v)
                diff[l]+=1
                diff[r+1]-=1
        vis=[False]*n
        curr=0
        for i in range(n):
            curr+=diff[i]
            vis[i]=curr>0
        ans=0
        i=0
        while i<n:
            if vis[i]:
                i+=1
                continue
            j=i
            while j<n and not vis[j]:
                j+=1
            length=j-i
            ans+=(length+2)//3
            i=j
        return ans