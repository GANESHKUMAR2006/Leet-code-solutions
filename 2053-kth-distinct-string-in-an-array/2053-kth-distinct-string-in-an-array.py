from collections import Counter
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        count=Counter(arr)
        newlist=[]
        for i in arr:
            if count[i]==1:
                newlist.append(i)
        if len(newlist)<k:
            return ""
        else:
            return newlist[k-1]