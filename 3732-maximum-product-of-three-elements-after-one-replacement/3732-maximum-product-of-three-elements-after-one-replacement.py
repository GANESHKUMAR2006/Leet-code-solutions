class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        base=max(nums[0]*nums[1]*nums[-1],nums[-1]*nums[-2]*nums[-3])
        res=base
        n=len(nums)
        for val in [-10**5,10**5]:
            for i in [0,1,-1,-2,-3]:
                new=nums[:]
                new[i]=val
                new.sort()
                candiate=max(new[0]*new[1]*new[-1],new[-1]*new[-2]*new[-3])
                res=max(res,candiate)
        return res