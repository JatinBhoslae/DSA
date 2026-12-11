class Solution(object):
    def isPalindrome(self, s):
        # Initialize two pointers
        left = 0
        right = len(s) - 1

        # Continue until both pointers meet or cross
        while left < right:

            # Skip special characters from the left
            # left < right ensures left doesn't cross right
            while left < right and not s[left].isalnum():
                left += 1

            # Skip special characters from the right
            # left < right ensures right doesn't cross left
            while left < right and not s[right].isalnum():
                right -= 1

            # Compare characters only if pointers haven't met
            # Convert to lowercase to ignore case differences
            if left < right and s[left].lower() != s[right].lower():
                return False

            # Move both pointers towards the center
            left += 1
            right -= 1

        return True


# Taking input
s = input("Enter a string: ")

# Create object and call function
obj = Solution()
result = obj.isPalindrome(s)

# Print result
print(result)

'''
Check whether a given string is a palindrome.
A palindrome reads the same forward and backward.

Conditions:
- Ignore spaces and special characters.
- Ignore uppercase and lowercase differences.
- Consider only letters and digits.

Example:
Input:
A man, a plan, a canal: Panama 

Output:
True

## Logic / Approach - #!(We use the Two Pointer Approach.)

1. Initialize left = 0 and right = len(s) - 1.

1.1 Check first left < right as main or outer loop as while loop

2. Move left forward until it points to an alphanumeric character. using inner while loop
    - before forward of left also check is left < right 
    - To avoid index out of range when it compare

3. Move right backward until it points to an alphanumeric character. using inner while loop
    - before backward of right also check is left < right 
    - To avoid index out of range when it compare

4. Compare both characters after converting them to lowercase.

5. If they are different, return False.

6. If they match, inc left and dec right.

7. If all characters match, return True.

4. Why do we check left < right everywhere?
This condition is important because it ensures that the two pointers do not cross each other.
'''


class Solution(object):
    def isPalindrome(self, s):
        new_str = ""

        for char in s:
            if char.isalnum():
                new_str += char.lower()

        if new_str == new_str[::-1]:
            return True
