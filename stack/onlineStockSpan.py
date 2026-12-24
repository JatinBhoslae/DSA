
class StockSpanner(object):

    def __init__(self):
        self.stack = []  # Stores [price, span] pairs so previous prices and their spans remain available across calls

    def next(self, price):
        count = 1  # Start with 1 because the current day itself is always included in the span

        while self.stack and self.stack[-1][0] <= price:  # Continue while the stack is not empty and the previous price is smaller than or equal to current price
            count += self.stack.pop()[1]  # Remove that previous price and add its entire span because those days are also included

        self.stack.append([price, count])  # Store the current price and its calculated span for future stock price calculations

        return count  # Return the number of consecutive days with prices less than or equal to the current price


# TCS NQT-style input
n = int(input())  # Read the total number of stock prices
prices = list(map(int, input().split()))

obj = StockSpanner()  # Create one object so the stack is maintained across all next() calls

for price in prices:  # Process each stock price one by one
    print(obj.next(price))  # Calculate and print the span for the current price

'''
You are given stock prices one by one.
For every new stock price, find the number of consecutive days (including the current day) for which the stock price was less than or equal to the current day's price.

Example:
prices = [100, 80, 60, 70, 60, 75, 85]

For price 75, look backwards:
- 75 → smaller or equal.
- 60 → smaller or equal.
- 70 → smaller or equal.
- 60 → smaller or equal.
- 80 → greater than 75, so stop.
Therefore, the span of 75 is 4.

## Logic / Approach

1. Create a class with an empty stack to store [price, span] pairs.

2. Whenever a new price arrives, initialize count = 1 because the current day is always included.

3. Check whether the stack is nonempty and the top price is less than or equal to the current price.
    #! while self.stack and self.stack[-1][0] <= price
4. If the condition is true, pop the top element from the stack.
5. Add its previously calculated span to the current count because those consecutive days are also included in the current span.
    #! count += self.stack.pop()[1]
    
6. Repeat this process until the stack becomes empty or the top price is greater than the current price.

7. Push the current price and its calculated span into the stack.

8. Return the current count.
9. Repeat for every incoming stock price.

'''

