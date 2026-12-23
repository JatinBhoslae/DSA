
class Solution(object):
    def removeKdigits(self, num, k):
        stack = []      # it store monotonic increasing stack

        for i in range(len(num)):  # Traverse every digit from left to right

            while stack and stack[-1] > num[i] and k > 0:  # Remove larger previous digits to make the number smaller
                stack.pop()  # Remove the previous larger digit
                k -= 1  # Decrease the number of digits, k is still need to remove

            stack.append(num[i])  # Add the current digit to the stack

        if k > 0:       
            stack = stack[:-k]  # Remove remaining digits from the end

        small_num = ("".join(stack)).lstrip("0")  # Convert stack to string and remove leading zeros

        # while small_num and small_num[0] == "0":
        #     small_num = small_num[1:]
        
        if small_num == "":
            return "0"  # Return zero if no digits remain

        return small_num  # Return the smallest possible number

num = input()  # Read the number as a string
k = int(input())  # Read the number of digits to remove

solution = Solution()
result = solution.removeKdigits(num, k)
print(result)  # Print the smallest possible number

'''
## You are given:
- num: A number represented as a string.
- k: Number of digits that must be removed.
Your task is to remove exactly k digits so that the remaining number is as small as possible.

Important conditions:
- Maintain the original order of remaining digits.
- Remove exactly k digits.
- Remove leading zeros from the final answer.
- If no digits remain, return "0".

Example:
num = "1432219"k = 3
Remove 4, 3, and one 2.

Remaining number: 1219

## Logic / Approach

1. Create an empty stack to store the digits.

2. Traverse the number from left to right.
3. Check whether the stack is empty or not.
    - If the stack's top digit is greater than the current digit and k > 0, remove the stack's top digit.
    - Decrease k because one digit has been removed.
    #! while stack and stack[-1] > num[i] and k > 0:
4. Continue removing previous larger digits while the conditions are satisfied.

5. Push the current digit into the stack.

6. After traversal, check whether k is still greater than zero.
    - If yes, remove the remaining k digits from the end using slicing.
    #! stack = stack[:-k]
    
7. Join the stack elements into a string.
8. Remove leading zeros using lstrip("0").
    #! small_num = "".join(stack).lstrip("0")

9. If the resulting string is empty, return "0".
    - Otherwise, return the final number.
'''
