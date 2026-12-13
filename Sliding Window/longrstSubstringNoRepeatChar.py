
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        substring_len = 0
        left = 0
        string = ""

        for i in range(len(s)):

            # Remove characters from the beginning until duplicate is removed
            while s[i] in string:
                string = string[1:]     # It exludes first character and restore in string 
                left += 1               # Inc left , reduced window

            # Add current character to the window
            string += s[i]

            # Calculate current window length
            right = i + 1               # Inc right, inc window

            # Update maximum substring length
            substring_len = max(substring_len, right - left)

        return substring_len


# Input
s = input()

# Execute
obj = Solution()
print(obj.lengthOfLongestSubstring(s))


'''
Given a string, find the length of the longest continuous substring that contains no repeating characters.

Example:
- Input: "abcabcbb"
- Longest substring: "abc"
- Output: 3

## Logic / Approach

1. Initialize left to track the starting position of the sliding window, and substring_len to count the length of substring.
2. Maintain a temporary string that stores the characters in the current window.

3. Traverse the original string using a for loop.

4. Check whether the current character already exists in the temporary string.
5. If a duplicate exists, remove one bye one character from the beginning of the temporary string until the duplicate is removed. 
    - to reomve firat chat use --> #! string = string [1:] --> remove first char
    - Move left forward simultaneously.

6. Add the current character to the temporary string.
7. Update right as i + 1
7. Calculate the current window length as right - left and update the maximum length.

8. Return the maximum length after traversing the complete string.

'''