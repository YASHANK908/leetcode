class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left=max(weights)
        right=sum(weights)

        while left<=right:
            capacity=(left+right)//2

            current_load=0
            current_days=1

            for weight in weights:

                if weight+current_load>capacity:
                    current_days+=1
                    current_load=weight
                else:
                    current_load+=weight
            if current_days<=days:
                right=capacity-1
            else:
                left=capacity+1

        return left