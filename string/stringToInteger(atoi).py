class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        result = 0      # Used To Store result
        sign = 1        # Used to check input is positive or not sign = 1 --> +ve and sign = -1 --> -ve , At start assume +ve
        i = 0           # Use to traverse through string s
        
        while i < len(s) and s[i] == " ":   # It check first i is less than and then check s[i] is blank , if yes then inc i --> Main aim is to ignore leading spaces
            i += 1
        
        if i < len(s) : # Now again it first check i is less than s 
            if s[i] == "-": # check s[i] = "_"
                sign = -1 # Yes then change sign to -1
                i += 1  
            elif s[i] == "+":   # check s[i] = "+"
                i += 1  

            # so this condition runs only for any one operator
        
        while i < len(s) and s[i].isdigit():    # It also check i is less than s and then checks s[i] is digit or not if yes then it enter in loop
            result = result * 10 + int(s[i])    # It help to ignore leading zeros also if input is non digit then exit the loop
            i +=  1
        
        result *= sign      # Acc to sign -1 or 1 it get multiplied with the result
        
        if result < -2**31:     # constrint
            return -2**31
        
        if result > 2**31 - 1:  # constrint
            return 2**31 - 1
        
        return result

# Take input from the user
s = input("Enter a string: ")

# Create an object of Solution class
obj = Solution()

# Call the function and print the result
print("Converted integer:", obj.myAtoi(s))

'''
Convert a given string into an integer while following these rules:
1. Ignore leading whitespaces.
2. Identify an optional + or - sign.
3. Read consecutive digits and convert them into an integer.
4. Stop when a non-digit character appears.
5. If no digit is found, return 0.
6. Keep the result within the 32-bit signed integer range.
Examples:
Input	        Output
"42"	        42
" -042"	        -42
"1337c0d3"	    1337
"0-1"	        0
"words and 987"	0
"91283472332"	2147483647

## Logic / Approach

1. Initialize result = 0 to store the converted number.
2. Initialize sign = 1 because the number is positive by default.
3. Initialize i = 0 to track the current index of the string.

4. Skip all leading spaces by checking s[i] == " ". Increment i until a non-space character is found. using while loop
    - Also check i < len(s)

5. Check whether the current character is a sign: first check i < len(s) using if then check inner condition
    - If it is -, change sign to -1.
    - If it is +, keep sign as 1.
    - Move i forward after processing the sign.

6. Start reading digits using a while loop. Continue as long as the index is valid and the current character is a digit.
    #!while i < len(s) and s[i].isdigit():

7. Convert each digit into an integer and build the number using:
    #!result = result * 10 + int(s[i])
    Here, multiplying by 10 shifts the existing number one decimal place to the left, and adding the new digit builds the next part of the number.

8. Increment i after processing each digit.

9. Once the digit-reading loop stops, multiply result by sign to make the number positive or negative.

10. Check whether the result exceeds the 32-bit integer range:
    - Minimum: if result < -2**31       return -2**31
    - Maximum: if result > 2**31 - 1    return 2**31 - 1 
    
11. Finally, return the converted integer.
'''


'''
String to Integer (atoi)

Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer.
The algorithm for myAtoi(string s) is as follows:

Whitespace: Ignore any leading whitespace (" ").
Signedness: Determine the sign by checking if the next character is '-' or '+', assuming positivity if neither present.
Conversion: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the string is reached. If no digits were read, then the result is 0.
Rounding: If the integer is out of the 32-bit signed integer range [-231, 231 - 1], then round the integer to remain in the range. Specifically, integers less than -231 should be rounded to -231, and integers greater than 231 - 1 should be rounded to 231 - 1.
Return the integer as the final result.

Example 1:
Input: s = "42"
Output: 42
Explanation:
The underlined characters are what is read in and the caret is the current reader position.
Step 1: "42" (no characters read because there is no leading whitespace)
         ^
Step 2: "42" (no characters read because there is neither a '-' nor '+')
         ^
Step 3: "42" ("42" is read in)
           ^

Example 2:
Input: s = " -042"
Output: -42
Explanation:
Step 1: "   -042" (leading whitespace is read and ignored)
            ^
Step 2: "   -042" ('-' is read, so the result should be negative)
             ^
Step 3: "   -042" ("042" is read in, leading zeros ignored in the result)
               ^
               
Example 3:
Input: s = "1337c0d3"
Output: 1337
Explanation:
Step 1: "1337c0d3" (no characters read because there is no leading whitespace)
         ^
Step 2: "1337c0d3" (no characters read because there is neither a '-' nor '+')
         ^
Step 3: "1337c0d3" ("1337" is read in; reading stops because the next character is a non-digit)
             ^

Example 4:
Input: s = "0-1"
Output: 0
Explanation:
Step 1: "0-1" (no characters read because there is no leading whitespace)
         ^
Step 2: "0-1" (no characters read because there is neither a '-' nor '+')
         ^
Step 3: "0-1" ("0" is read in; reading stops because the next character is a non-digit)
          ^

Example 5:
Input: s = "words and 987"
Output: 0
Explanation:
Reading stops at the first non-digit character 'w'.
'''
