
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0

        for bit in range(32):
            count = 0

            for num in nums:
                if num & (1 << bit):
                    count += 1

            if count % 3 != 0:
                result |= (1 << bit)

        if result >= (1 << 31):
            result -= (1 << 32)

        return result
