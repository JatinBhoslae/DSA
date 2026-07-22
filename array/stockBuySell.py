class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        # profit = 0
        # for i in range(len(prices)):
        #     for j in range(i+1,len(prices)):
        #         profit = max(prices[j]-prices[i],profit)
        

        # if profit < 0:
        #     return 0
        # else:
        #     return profit

        min_price = prices[0]
        max_profit = 0
        for price in prices:
            if price < min_price:
                min_price = price
            else :
                profit = price - min_price
                if profit > max_profit:
                    max_profit = profit
                # max_profit = max(profit, max_profit)
        return max_profit

'''
Logic
Track:
min_price → lowest price till now
max_profit → best profit

Steps
if current price < min_price → update min_price = current price
else → calculate profit = current price - min_price
update max_profit

Example 1
Input: arr = [10, 7, 5, 8, 11, 9]
Output: 6
Explanation: Buy on day 3 (price = 5) and sell on day 5 (price = 11), profit = 11 - 5 = 6.

Example 2
Input: arr = [5, 4, 3, 2, 1]
Output: 0
Explanation: In this case, no transactions are made. Therefore, the maximum profit remains 0.
'''
