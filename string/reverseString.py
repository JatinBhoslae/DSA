
class Solution(object):

    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None
        """

        # Initialize two pointers.
        left = 0
        right = len(s) - 1

        # Continue until both pointers meet or cross.
        while left < right:

            # Swap the characters at left and right positions.
            s[left], s[right] = s[right], s[left]

            # Move left pointer forward.
            left += 1

            # Move right pointer backward.
            right -= 1


# ---------------- INPUT ----------------

# Take characters separated by spaces.
s = input("Enter characters separated by space: ").split()

# Call the function.
Solution().reverseString(s)

# Print the reversed list.
print("Reversed string:", "".join(s))

'''
Given a list of characters, reverse the order of the characters in-place.
In-place means modifying the original list instead of creating another list for the reversed result.

Example:

Before:
['h', 'e', 'l', 'l', 'o']

After:
['o', 'l', 'l', 'e', 'h']

# Logic / Approach
We use the Two Pointers technique.
1. Initialize left = 0 to point at the first character.
2. Initialize right = len(s) - 1 to point at the last character.
3. Run a loop while left < right.
4. Swap the characters at both pointer positions.
5. Move left one step forward.
6. Move right one step backward.
7. Stop when both pointers meet or cross.
'''
