# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
       lp=1
       rp=n
       while lp<rp:
        md=lp+(rp-lp)//2
        if isBadVersion(md):
            rp=md
        else:
            lp=md+1
       return rp
        
     