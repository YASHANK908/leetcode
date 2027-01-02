class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        price=prices[0]
        profit=0
        max_profit=0

        for i in range(1,len(prices)):
            if prices[i]<price:
                price=prices[i]
            profit=prices[i]-price
            max_profit=max(max_profit,profit)
       
        return max_profit