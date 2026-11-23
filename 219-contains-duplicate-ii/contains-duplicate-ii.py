class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        last_seen={}

        for right,num in enumerate(nums):
            if num in last_seen and right-last_seen[num]<=k:
                return True
            last_seen[num]=right
        return False
        