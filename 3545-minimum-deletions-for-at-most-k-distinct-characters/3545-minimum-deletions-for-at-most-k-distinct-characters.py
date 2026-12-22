
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp = {}
        for ch in s:
            if ch not in mp:
                mp[ch] = 1
            else:
                mp[ch]+=1
        
        ans = []
        for ch in mp:
            ans.append(mp[ch])
        ans.sort()
        return sum(ans[:-k])