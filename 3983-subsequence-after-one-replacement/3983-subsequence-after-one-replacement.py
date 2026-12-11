class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m,n=len(s),len(t)
        left=[-1]*m
        j=0
        for i,ch in enumerate(t):
            if j<m and s[j]==ch:
                left[j]=i
                j+=1
        if j==m:
            return True
        right=[-1]*m
        j=m-1
        for i in range(n-1,-1,-1):
            if j>=0 and s[j]==t[i]:
                right[j]=i
                j-=1
        for i in range(m):
            if i>0 and left[i-1]==-1:
                continue
            if i<m-1 and right[i+1]==-1:
                continue
            prev=-1 if i==0 else left[i-1]
            next=n if i==m-1 else right[i+1]
            if prev+1<next:
                return True
        return False