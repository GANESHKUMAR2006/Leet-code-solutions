class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {x:i for i,x in enumerate(nums)}
        for x,y in operations:
            index = pos[x]
            pos.pop(x)
            pos[y] = index 
            nums[index] = y

        return nums