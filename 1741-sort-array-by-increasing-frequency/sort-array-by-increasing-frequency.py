from collections import Counter
class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        count=Counter(nums)
        sor_num=result = sorted(nums, key=lambda num: (count.get(num), -num))
        return sor_num