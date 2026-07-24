class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        result = 0
        max_result = 0
        for i in range(len(s)):
            if s[i] == "(":
                result += 1
                max_result = max(result, max_result)
            if s[i] == ")":
                result -= 1
        return max_result
            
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