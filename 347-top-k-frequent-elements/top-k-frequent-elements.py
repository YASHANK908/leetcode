from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count=Counter(nums)
        output=[]
        while len(output)<k:
            num=max(count,key=count.get)
            output.append(num)
            count.pop(num)
        return output



        