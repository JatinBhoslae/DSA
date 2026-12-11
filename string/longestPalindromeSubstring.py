class Solution(object):
    def longestPalindrome(self, s):
        # Stores the longest palindrome found so far
        longest = ""

        # Receives the left and right boundaries of the palindrome's center
        def expand(left, right):

            # Continue expanding while:
            # 1. left is inside the string
            # 2. right is inside the string
            # 3. characters at left and right are equal
            while left >= 0 and right < len(s) and s[left] == s[right]:

                # Move one step outward on both sides
                left -= 1
                right += 1

            # After the loop stops, left and right are one position
            # outside the actual palindrome.
            #
            # Therefore:
            # left + 1 → first character of the palindrome
            # right     → exclusive ending index in Python slicing
            return s[left + 1:right]

        # Treat every character as a possible center
        for i in range(len(s)):

            # Odd-length palindrome:
            # The center is one character, so left and right start at i
            # Example: "aba"
            odd = expand(i, i)

            # Even-length palindrome:
            # The center is between two characters
            # So left = i and right = i + 1
            # Example: "abba"
            even = expand(i, i + 1)

            # If the odd palindrome is longer, update longest
            if len(odd) > len(longest):
                longest = odd

            # If the even palindrome is longer, update longest
            if len(even) > len(longest):
                longest = even

        # Return the longest palindrome found
        return longest

# Take input from the user
s = input("Enter a string: ")

# Create an object of Solution class
obj = Solution()

# Call the function and display the result
print("Longest Palindromic Substring:", obj.longestPalindrome(s))

# They want you to find the longest contiguous substring that is a palindrome—a string that reads the same forward and backward.
# For example, in "babad", both "bab" and "aba" are palindromes, and the answer can be either one.
# The approach is to treat each character or gap between characters as a center, 
# expand outward while characters match, and return the longest palindrome found.

# Approch
# 1. Initialize `longest` to store the longest palindrome found so far.
# 2. For each character, consider it as a possible palindrome center.
# 3. Expand outward while the left and right characters are equal.
# 4. Check both odd-length and even-length palindromes.
# 5. For odd treat left and right equal and for right left as current char and right as current + 1
# 5. Compare each palindrome with `longest` and update if it is longer.
# 6. Return `longest` after checking all possible centers.

'''
## Logic / Approach - Expand Around Center

1. First, create an empty string longest to store the longest palindrome found so far.

2. Create a helper function expand(left, right) that takes two pointers. These pointers represent the possible center of a palindrome.

3. Check three conditions inside the while loop:
    - left >= 0: Left pointer must stay within the string.
    - right < len(s): Right pointer must stay within the string.
    - s[left] == s[right]: Both characters must match.
4. If all three conditions are true, move the pointers outwards:
    - Decrease left by 1.
    - Increase right by 1.
    left -= 1
    right += 1

5. When the loop stops, the pointers have moved outside the valid palindrome. So return the actual palindrome using s[left + 1:right].

6. Now iterate through every index of the string because every index can be a possible palindrome center.
7. For every index, check two cases:
    - Odd-length palindrome: Both pointers start at the same index using expand(i, i).
    - Even-length palindrome: Pointers start at adjacent indexes using expand(i, i + 1).
    
8. Compare the length of the odd palindrome with longest. If it is longer, update longest.
9. Do the same comparison for the even palindrome.

10. After checking all possible centers, return longest, which contains the longest palindromic substring.
'''

'''
Longest Palindromic Substring

Given a string s, return the longest palindromic substring in s.

Example 1:
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.

Example 2:
Input: s = "cbbd"
Output: "bb"
'''
