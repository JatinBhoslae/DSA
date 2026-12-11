
class Solution(object):

    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """

        # If the list is empty, return an empty string.
        if not strs:
            return ""

        # Take the first string as the initial prefix.
        prefix = strs[0]

        # Find the length of the shortest string.
        min_length = min(len(s) for s in strs)

        # Compare characters position by position.
        for i in range(min_length):

            # Start from the second string.
            for j in range(1, len(strs)):

                # If characters don't match, return the prefix before i.
                if prefix[i] != strs[j][i]:
                    return prefix[:i]

        # If all characters match, return the prefix up to min_length.
        return prefix[:min_length]


# ---------------- INPUT ----------------

# Take the number of strings.
n = int(input("Enter number of strings: "))

# Take the strings as input.
strs = input("Enter strings separated by space: ").split()

# Call the function.
result = Solution().longestCommonPrefix(strs)

# Print the result.
print("Longest Common Prefix:", result)

    
'''
Given an array of strings, find the longest common prefix shared by all strings.

If there is no common prefix, return an empty string.

Example:
strs = ["flower", "flow", "flight"]
    - flower starts with fl
    - flow starts with fl
    - flight starts with fl
Therefore, the answer is "fl".

## Logic / Approach

1. Check whether the input list is empty. If yes, return "".

2. Take the first string as the reference prefix.

3. Find the length of the shortest string because a common prefix cannot be longer than it.

4. Use the outer loop to compare characters at each index.
5. Use the inner loop to compare that character with the same index in every other string.

6. If any character doesn't match, return the substring before that index.

7. If all characters match, return the prefix up to min_length.
'''

'''
Longest Common Prefix

Write a function to find the longest common prefix string amongst an array of strings.
If there is no common prefix, return an empty string "".

Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"

Example 2:
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
'''


