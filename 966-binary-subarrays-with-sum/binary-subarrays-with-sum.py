class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        count=0
        prefix_sum=0
        freq={0:1}

        for num in nums:
            prefix_sum+=num
            needed=prefix_sum-goal
            count+=freq.get(needed,0)
            freq[prefix_sum]=freq.get(prefix_sum,0)+1
        return count
        