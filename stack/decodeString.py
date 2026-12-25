class Solution(object):
    def decodeString(self, s):

        stack = []  # Store previous strings and their repetition counts
        num = 0  # Build the number before an opening bracket
        curr = ""  # Store the currently decoded string

        for i in s:  # Traverse each character in the input string
            
            if i.isdigit():  # Check whether the current character is a digit
                num = num * 10 + int(i)  # Build multi-digit numbers like 12 or 100

            elif i == '[':  # When an opening bracket is found
                stack.append((curr, num))  # Save the previous string and repetition count
                curr = ""  # Start decoding the string inside the bracket
                num = 0  # Reset number for the next repetition count

            elif i.isalpha():  # Check whether the current character is an alphabet
                curr += i  # Add the character to the current string

            else:  # When a closing bracket ']' is found
                prev_str, number = stack.pop()  # Retrieve the previous string and repetition count
                curr = prev_str + (curr * number)  # Repeat current string and attach it to previous string

        return curr  # Return the fully decoded string


# TCS NQT-style input
s = input()  # Read the encoded string
obj = Solution()  # Create an object of Solution
print(obj.decodeString(s))  # Decode and print the string


'''
The question gives you an encoded string containing:
- Numbers: How many times a string should repeat.
- [ : Starting point of the string to repeat.
- ] : Ending point of the string to repeat.
You need to decode the string and return the final result.

For example:
3[a2[c]]
- 2[c] becomes cc.
- a2[c] becomes acc.
- 3[acc] becomes accaccacc.

## Logic / Approach

1. Create an empty stack to store previous strings and their repetition counts. ["", num]
    - Initialize num = 0 to build the repetition number.
    - Initialize curr = "" to store the current decoded string.

2. Traverse each character of the input string.

3. If the character is a digit, build the number using num = num * 10 + int(i). This also supports multi-digit numbers.

4. If the character is [, push the current string and number as a pair into the stack. [curr, num]
    - Reset curr and num because we are starting a new inner string.

5. If the character is an alphabet, append it to curr. Genrate curr string

6. If the character is ], pop the previous string and repetition number from the stack. 
    #! prev_str , num = stack.pop()

10. Repeat the current string by that number and attach it to the previous string.
11. After traversing all characters, return curr.

'''
