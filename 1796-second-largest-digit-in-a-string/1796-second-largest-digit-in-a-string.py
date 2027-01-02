class Solution:
    def secondHighest(self, s: str) -> int:
     new=[]
     for i in s:
        if i in ["0","1","2","3","4","5","6","7","8","9"]:
            new.append(int(i))
     new=set(new)
     new=list(new)
     new.sort(reverse=True)
     if len(new)<=1:
        return -1
     return new[1]
        