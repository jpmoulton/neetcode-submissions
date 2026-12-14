class Solution:


    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0

        cur_min_price = prices[0]

        for price in prices:
            if price < cur_min_price:
                cur_min_price = price
            profit = price - cur_min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit