class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans=float('inf')
        for i in range(len(s)):
            if s[i]==s[len(s)-i-1]:
                ans=min(i,len(s)-i-1,ans)
        return ans if ans!=float('inf') else -1