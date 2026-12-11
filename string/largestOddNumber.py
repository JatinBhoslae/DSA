
class Solution(object):

    def largestOddNumber(self, num):
        """
        :type num: str
        :rtype: str
        """

        # Start from the last index and move towards the first index.
        for i in range(len(num) - 1, -1, -1):

            # Check whether the current digit is odd.
            if int(num[i]) % 2 == 1:

                # Return the substring from index 0 to i (inclusive).
                return num[:i + 1]

        # If no odd digit is found, return an empty string.
        return ""


# ---------------- INPUT ----------------

# Take the number as a string because the problem requires string input.
num = input("Enter a number: ")

# Create an object of Solution and call the function.
result = Solution().largestOddNumber(num)


# ---------------- OUTPUT ----------------

print("Largest odd number:", result)

'''
Given a string containing only digits, find the largest-valued odd number that is a non-empty prefix of the given string.
Return that prefix as a string.

Example:
num = "354276"

Possible prefixes:
- "3" → Odd
- "35" → Odd
- "354" → Even
- "3542" → Even
- "35427" → Odd
- "354276" → Even
The largest odd prefix is:
"35427"

## Logic / Approach
We use a reverse traversal to find the last odd digit.

1. Start from the last index of the string using range(len(num)-1, -1, -1).
2. Move backwards, checking each digit.
3. Convert the current character into an integer using int(num[i]).
4. Check whether the digit is odd using % 2 == 1.
5. When an odd digit is found, return num[:i+1].
6. If no odd digit is found, return an empty string.
'''


# find the rightmost odd digit and return everything from the beginning up to that digit.

'''
Largest Odd Number in String

You are given a string num, representing a large integer. 
Return the largest-valued odd integer (as a string) that is a non-empty substring of num, 
or an empty string "" if no odd integer exists.
A substring is a contiguous sequence of characters within a string.

Example 1:
Input: num = "52"
Output: "5"
Explanation: The only non-empty substrings are "5", "2", and "52". "5" is the only odd number.

Example 2:
Input: num = "4206"
Output: ""
Explanation: There are no odd numbers in "4206".

Example 3:
Input: num = "35427"
Output: "35427"
Explanation: "35427" is already an odd number.
'''
