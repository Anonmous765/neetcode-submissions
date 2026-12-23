class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sliding window????

        profit = 0

        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                profit = max(profit, prices[j] - prices[i])

        return profit

        