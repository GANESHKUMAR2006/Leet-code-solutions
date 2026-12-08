class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        val = float('inf')
        ans = float('inf')
        total = sum(nums)
        pref = 0

        for i in range(n):
            pref+=nums[i]
            if n-1==i:
                value = abs(total//n) 
                if value<val:
                    val = value 
                    ans = i 
            else:
                temp = abs((pref//(i+1))-((total-pref)//(n-i-1)))
                print(temp)
                if temp<val:
                    val = temp 
                    ans = i
            
        return ans