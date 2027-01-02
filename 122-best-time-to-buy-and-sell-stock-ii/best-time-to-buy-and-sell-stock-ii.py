class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        profit=0
        max_profit=0
        for i in range(1,len(prices)):
            if prices[i]>prices[i-1]:
                profit+=prices[i]-prices[i-1]
            
            max_profit=max(max_profit,profit)
        return profit
        