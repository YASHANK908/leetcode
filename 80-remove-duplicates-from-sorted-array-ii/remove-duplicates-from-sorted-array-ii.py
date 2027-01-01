class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left=2
        for right in range(left,len(nums)):
            if nums[right]!=nums[left-2]:
                nums[left]=nums[right]
                left+=1
        return left

        