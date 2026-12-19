class Solution:
    def GCD(self, n1, n2):
        small = min(n1, n2)             # Find the smaller number because GCD cannot exceed it.
        gcd = 1                         # Initialize GCD for positive integers.

        for i in range(1, small + 1):   # Check every possible divisor.
            if n1 % i == 0 and n2 % i == 0:  # Check whether i divides both numbers.
                gcd = i                # Update GCD whenever a common divisor is found.

        return gcd                      # Return the largest common divisor.
    
class Solution:
    def GCD(self, n1, n2):
        while n2 != 0:              # Continue until the remainder becomes zero.
            n1, n2 = n2, n1 % n2   # Replace numbers with divisor and remainder.

        return n1                   # The last non-zero divisor is the GCD.