class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """

        # Stores the total number of set bits (1s).
        count = 0

        # Continue until all set bits are removed.
        while n != 0:

            # Remove the rightmost set bit using bitwise AND.
            n = n & (n - 1)

            # One set bit has been removed.
            count += 1

        # Return the total number of set bits.
        return count


# Take input from the user.
n = int(input("Enter a number: "))

# Create an object.
obj = Solution()

# Call the function.
result = obj.hammingWeight(n)

print("Number of set bits:", result)


'''
- Given an unsigned integer n, return the number of set bits (1s) in its binary representation.
- This is also called the Hamming Weight.
Example:
Input:  n = 11
Binary: 1011
Output: 3

Because there are three 1s in the binary representation.

## Logic / Approach

1. Initialize a variable count = 0 to store the number of set bits.

2. Run a while loop until n becomes zero.

3. In every iteration, perform n & (n - 1).
    - This operation removes the rightmost set bit (rightmost 1) from n.
    #! n = n & (n - 1)

4. Increment count by 1 because we have removed one set bit.
    #! count += 1

5. Repeat until all set bits are removed and n becomes zero.
6. Finally, return count.
'''

#------------------GENRAL APPROCH-------------------------#

class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        binary = ""
        while n // 2 != 0:
            binary += str(n % 2)
            n = n // 2 

        binary += str(n % 2)
        count = 0

        for i in binary:
            if i == "1":
                count += 1
        
        return count 