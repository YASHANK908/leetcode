class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        Sum=0
        left=0
        min_length=float('inf')

        for right in range(len(nums)):
            Sum+=nums[right]
            while Sum>=target:
                if right-left+1<min_length:
                    min_length=right-left+1
                Sum-=nums[left]
                left+=1
        return 0 if min_length==float('inf') else min_length
        