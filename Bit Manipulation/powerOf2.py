class Solution(object):
    def isPowerOfTwo(self, n):
        """
        :type n: int
        :rtype: bool
        """

        # 0 and negative numbers cannot be powers of 2.
        if n <= 0:
            return False

        # A power of 2 has exactly one set bit.
        # n & (n-1) removes the rightmost set bit.
        # If the result is 0, n is a power of 2.
        return (n & (n - 1)) == 0

#--------------------INPUT---------------------------#
# Take input from the user.
n = int(input("Enter a number: "))

# Create an object.
obj = Solution()

# Call the function.
result = obj.isPowerOfTwo(n)

print(result)

'''
## What they want
- Given an integer n, determine whether it is a power of 2.
- A power of 2 is a number that can be expressed as \(2^x\), where x is a non-negative integer.
- Return True if it is a power of 2; otherwise, return False.
- Zero and negative numbers are not powers of 2.
Example:
Input: n = 16Output: TrueInput: n = 12Output: False


##. Logic / Approach (Bit Manipulation)
1. First, check whether n is less than or equal to 0.
    - If yes, return False because powers of 2 are always positive.
    
2. Every power of 2 has exactly one set bit (1) in its binary representation.
    Example:
    - 2 → 0010
    - 4 → 0100
    - 8 → 1000
    - 16 → 10000
    
3. Subtract 1 from n. i.e (n - 1)
    - When we subtract 1 from a power of 2, its only set bit becomes 0, and all bits to its right become 1.
    Example:
    n     = 1000
    n - 1 = 0111

4. Perform bitwise AND (&) between n and n - 1.
    - The AND operation returns 1 only when both corresponding bits are 1.
    - Since a power of 2 has only one set bit, the result becomes zero.
    #! n & (n - 1)
5. Check whether the result is equal to zero.
    - If zero, return True because n has exactly one set bit.
    - Otherwise, return False because it has more than one set bit.
    #! return (n & (n - 1)) == 0
'''


#------------------Normal Approch--------------------#
class Solution(object):
    def isPowerOfTwo(self, n):
        if n <= 0:
            return False

        i = 0

        while 2**i <= n:
            if 2**i == n:
                return True

            i += 1

        return False
