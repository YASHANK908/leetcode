class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        smaller=[]
        equals=[]
        greater=[]

        for i in range(len(nums)):
            if nums[i]<pivot:
                smaller.append(nums[i])
            elif nums[i]>pivot:
                greater.append(nums[i])
            else:
                equals.append(nums[i])
        return smaller+equals+greater
        