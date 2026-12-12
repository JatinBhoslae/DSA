
class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """

        # Store integer values and their corresponding Roman symbols
        # Keep them in descending order
        values = [
            1000, 900, 500, 400,
            100, 90, 50, 40,
            10, 9, 5, 4, 1
        ]

        symbols = [
            "M", "CM", "D", "CD",
            "C", "XC", "L", "XL",
            "X", "IX", "V", "IV", "I"
        ]

        # Stores the final Roman numeral
        result = ""

        # Traverse all integer values from largest to smallest
        for i in range(len(values)):

            # Keep using the current Roman value
            # as long as it can be subtracted from num
            while num >= values[i]:

                # Subtract the current value from num
                num -= values[i]

                # Append its corresponding Roman symbol
                result += symbols[i]

        # Return the final Roman numeral
        return result


# Take input from the user
num = int(input("Enter an integer: "))

# Create an object of Solution class
obj = Solution()

# Call the function and print the result
print("Roman numeral:", obj.intToRoman(num))

'''
You are given an integer num. You need to convert it into its Roman numeral representation.

Roman numeral values:
Integer	Roman
1	I
4	IV
5	V
9	IX
10	X
40	XL
50	L
90	XC
100	C
400	CD
500	D
900	CM
1000 M

Important: Some values use subtraction notation, such as IV, IX, XL, XC, CD, and CM.

## Logic / Approach
1. Create two lists:
    - values stores integer values in descending order.
    - symbols stores their corresponding Roman symbols in the same order.
2. Initialize an empty string result to store the final Roman numeral.

3. Traverse the values list from the largest value to the smallest value using a for loop.
4. For every value, check whether the remaining num is greater than or equal to that value.
    while num >= values[i]:
5. If the condition is true, subtract that value from num.
    num -= values[i]
6. Append the corresponding Roman symbol to result.
    result += symbols[i]

7. Repeat the subtraction and appending until num becomes smaller than the current value.
8. Move to the next smaller value and repeat the process.

9. Once all values are processed, return result.

Why descending order?

We always use the largest possible Roman value first. 
This ensures that we construct the Roman numeral using the fewest necessary symbols and correctly handle subtraction cases.
'''
