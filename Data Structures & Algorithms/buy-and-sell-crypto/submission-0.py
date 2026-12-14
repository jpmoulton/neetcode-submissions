class Solution:

    # We are looking for the highest day - lowest day

    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0

        cur_min_price = 100

        for i in range(len(prices)):
            if prices[i] < cur_min_price:
                cur_min_price = prices[i]
            cur_profit = prices[i] - cur_min_price
            if cur_profit > max_profit:
                max_profit = cur_profit
        
        return max_profit