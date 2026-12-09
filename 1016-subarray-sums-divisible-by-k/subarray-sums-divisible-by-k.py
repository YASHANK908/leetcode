class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        count=0
        prefix_sum=0
        freq={0:1}

        for num in nums:
            prefix_sum+=num
            remainder=prefix_sum%k
            count+=freq.get(remainder,0)
            freq[remainder]=freq.get(remainder,0)+1
        return count
        