class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        count=set()
        for num in nums:
            if num in count:
                return True
            count.add(num)
        return False
        