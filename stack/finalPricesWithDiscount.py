
class Solution(object):
    def finalPrices(self, prices):
        stack = []                         # Store indices of prices waiting for discounts
        result = list(prices)              # Create a copy of original prices

        for i in range(len(prices)):       # Traverse the prices array

            # Find previous prices that are greater than or equal to current price
            while stack and prices[stack[-1]] >= prices[i]:
                index = stack.pop()                             # Reove stack top
                result[index] = prices[stack[-1]] - prices[i]  # Apply discount

            stack.append(i)                # Push current index into stack

        return result                      # Return final discounted prices

n = int(input())                           # Take number of prices
prices = list(map(int, input().split()))   # Take prices as input

obj = Solution()                           # Create Solution object
print(*obj.finalPrices(prices))            # Print final prices

'''
Given an array of prices, find the first price on the right side that is less than or equal to the current price.
- Subtract that price as a discount.
- If no such price exists, keep the original price.
- Return the final discounted prices.

Example:
prices = [8, 4, 6, 2, 3]
Explanation:
Price	Discount	Final price
8	    4	        4
4	    2         	2
6	    2	        4
2	    -	        2
3	    -	        3
Answer: [4, 2, 4, 2, 3]

## Logic / Approach

1. Create an empty stack to store the indices of prices whose discounts are not yet found.
    - Create a copy of the original prices array in result because we need to update discounted prices without modifying the original array.

2. Traverse the prices array from left to right.
    - For every current price, check whether the stack is empty or not.
    - If the stack is not empty, compare the current price with the price at the index stored at the top of the stack.
    - If the current price is less than or equal to the previous price, it becomes the discount for that previous price.
    
3. Pop the index from the stack and store it in a variable called index.
4. Subtract the current price from the original price at that index and update the corresponding position in result.

5. Continue popping while the current price is less than or equal to the prices represented by the indices at the top of the stack.

6. Once the condition becomes false or the stack becomes empty, push the current index into the stack because its discount has not been found yet.

7. After completing the traversal, return the updated result array. 
    - Any indices remaining in the stack retain their original prices because no valid discount was found.
'''
