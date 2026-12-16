class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:
            return 1
        pref = [0]*n 
        suff = [0]*n 

        count = 1

        for i in range(n-1):
            pref[i]= count 
            if nums[i]<=nums[i+1]:
                count+=1
            else:
                count = 1 
        pref[-1]=count
        count = 1

        for i in range(n-1,0,-1):
            suff[i] = count 
            if nums[i]>=nums[i-1]:
                count+=1
            else:
                count = 1 
        suff[0] = count
        ans = max(max(pref),pref[n-2]+1,suff[1]+1)

        for i in range(1,n-1):
            ans = max(ans,pref[i-1]+1,suff[i+1]+1)
            if nums[i-1]<=nums[i+1]:
                ans = max(pref[i-1]+1+suff[i+1],ans)
                
        return ans