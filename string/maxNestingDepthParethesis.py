
class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """

        # Tracks the current nesting depth
        result = 0

        # Stores the maximum depth encountered so far
        max_result = 0

        # Traverse every character in the string
        for i in s:

            # Opening parenthesis increases the current depth
            if i == "(":
                result += 1

                # Update maximum depth if current depth is greater
                max_result = max(result, max_result)

            # Closing parenthesis decreases the current depth
            if i == ")":
                result -= 1

        # Return the maximum nesting depth
        return max_result


# Take input from the user
s = input("Enter a parentheses string: ")

# Create an object of Solution class
obj = Solution()

# Call the function and print the result
print("Maximum Nesting Depth:", obj.maxDepth(s))

            
# Find the maximum nesting depth of parentheses in the string — 
# the maximum number of opening parentheses ( active before their matching ).

# Approch
# 1.Start depth = 0 and max_depth = 0.
# 2.For every (, increase depth.
# 3.Update max_depth if the current depth is greater.
# 4.For every ), decrease depth.
# 5.Return max_depth.

# Maximum Nesting Depth of the Parentheses

'''
Given a valid parentheses string s, return the nesting depth of s. The nesting depth is the maximum number of nested parentheses.

Example 1:
Input: s = "(1+(2*3)+((8)/4))+1"
Output: 3
Explanation:
Digit 8 is inside of 3 nested parentheses in the string.

Example 2:
Input: s = "(1)+((2))+(((3)))"
Output: 3
Explanation:
Digit 3 is inside of 3 nested parentheses in the string.

Example 3:
Input: s = "()(())((()()))"
Output: 3
'''