
class Solution(object):

    def rotateString(self, s, goal):
        """
        :type s: str
        :type goal: str
        :rtype: bool
        """

        # If both strings have different lengths,
        # rotation is not possible.
        if len(s) != len(goal):
            return False

        # Try every possible rotation.
        for i in range(len(s)):

            # Rotate the string by moving the first i characters to the end.
            temp = s[i:] + s[:i]

            # Check whether the rotated string matches goal.
            if temp == goal:
                return True

        # If no rotation matches goal, return False.
        return False


# ---------------- INPUT ----------------

s = input("Enter first string: ")
goal = input("Enter goal string: ")

# Call the function.
result = Solution().rotateString(s, goal)

# Print the result.
print(result)

'''
Given two strings s and goal, check whether goal can be obtained by rotating string s.
A rotation means moving some characters from the beginning of the string to its end while maintaining their original order.

## Logic / Approach

1. First, check whether both strings have equal lengths. If not, return False.

2. Use a loop from 0 to len(s)-1 to try every possible rotation.

3. Use slicing to rotate the string.
4. s[i:] takes characters from index i to the end.
5. s[:i] takes characters from the beginning up to index i-1.
6. Join both parts to create the rotated string.

7. Compare the rotated string with goal.
8. If they match, return True. Otherwise, after checking all rotations, return False.

Important code line
# temp = s[i:] + s[:i]

'''

'''
Rotate String

Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.
A shift on s consists of moving the leftmost character of s to the rightmost position.

For example, if s = "abcde", then it will be "bcdea" after one shift.

Example 1:
Input: s = "abcde", goal = "cdeab"
Output: true

Example 2:
Input: s = "abcde", goal = "abced"
Output: false
'''

class Solution(object):

    def rotateString(self, s, goal):
        # Both strings must have equal lengths.
        # Check whether goal exists inside s + s.
        return len(s) == len(goal) and goal in s + s

'''
Logic / Approach
We use string concatenation to avoid checking every rotation individually.

Step 1: Check lengths
len(s) == len(goal)
Both strings must have the same length because rotation doesn't change the number of characters.

Step 2: Concatenate the string with itself
s + s
Example:
s = "abcde"
s + s = "abcdeabcde"

Step 3: Check whether goal exists
goal in s + s
All possible rotations of s will appear as substrings inside s + s.
'''
