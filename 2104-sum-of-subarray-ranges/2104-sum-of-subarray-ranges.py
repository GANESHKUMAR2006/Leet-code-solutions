class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0 
        n = len(nums)
        for i in range(n):
            minima = nums[i]
            maxima = nums[i]
            for j in range(i+1,n):
                minima = min(minima,nums[j])
                maxima = max(maxima,nums[j])
                ans+=maxima-minima
        return ans 