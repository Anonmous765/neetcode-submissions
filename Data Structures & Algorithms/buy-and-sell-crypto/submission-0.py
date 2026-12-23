class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sliding window????

        profit = 0

        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                curr_profit = max(0, prices[j] - prices[i])
                if curr_profit > profit:
                    profit = curr_profit
                    
        return profit

        