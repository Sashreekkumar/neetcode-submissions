class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minbuy = prices[0]
        maxProfit = 0
        for i in range(len(prices)):
            maxProfit = max(maxProfit, prices[i]-minbuy)
            minbuy = min(minbuy, prices[i])
            

        return maxProfit


        