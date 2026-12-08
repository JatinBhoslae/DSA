class Solution:
    def isPalindrome(self, x) :
        if x < 0:
            return False

        original_num = str(x)
        rev_num = "".join(reversed(original_num)) 

        return original_num == rev_num

class Solution(object):
    def isPalindrome(self, x):
        x = str(x)

        return x == x[::-1]

class Solution(object):
    def reverse(self, x):

        # Store the sign
        sign = -1 if x < 0 else 1

        # Convert absolute value to string and reverse it
        rev_num = str(abs(x))[::-1]     # rev_num = " ".join(reversed(original_num))

        # Set the 32-bit limit
        limit = str(2**31) if sign == -1 else str(2**31 - 1)

        # Remove leading zeros
        rev_num = rev_num.lstrip('0')

        # Check range before integer conversion
        if len(rev_num) > len(limit):
            return 0

        if len(rev_num) == len(limit) and rev_num > limit:
            return 0

        # Convert to integer and restore sign
        return sign * int(rev_num or "0")


class Solution(object):
    def reverse(self, x):
        sign = -1 if x < 0 else 1
        x = abs(x)

        rev_num = 0
        limit = 2**31 if sign == -1 else 2**31 - 1

        while x > 0:
            digit = x % 10

            if rev_num * 10 + digit > limit:
                return 0

            rev_num = rev_num * 10 + digit
            x //= 10

        return sign * rev_num