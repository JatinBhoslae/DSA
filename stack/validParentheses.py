class Solution(object):
    def isValid(self, s):
        stack = []  # Create an empty stack

        for i in s:  # Traverse each character

            # If opening bracket, push into stack
            if i in "({[":
                stack.append(i)

            else:
                # If stack is empty, no opening bracket to match
                if len(stack) == 0:
                    return False

                # Remove the top opening bracket
                top = stack.pop()

                # Check if opening and closing brackets match
                if top == "(" and i != ")":
                    return False
                elif top == "{" and i != "}":
                    return False
                elif top == "[" and i != "]":
                    return False

        # If stack is empty, all brackets are matched
        return len(stack) == 0

# Main program
s = input()

solution = Solution()
print(solution.isValid(s))

'''
You are given a string s containing brackets: (), {}, and [].

You need to check whether the brackets are valid (properly opened and closed in the correct order).

Return:
- True → If all brackets are correctly matched.
- False → If brackets are mismatched, incorrectly ordered, or left unclosed.
Examples:
Input: s = "()[]{}"Output: TrueInput: s = "([)]"Output: FalseInput: s = "{[]}"Output: True



## Logic / Approach (Stack)
We use a stack because it follows LIFO (Last In, First Out).

1. Create an empty stack.
2. Traverse the string character by character.
3. If the character is an opening bracket (, {, [ → Push it into the stack.
4. If the character is a closing bracket:
    - First check if the stack is empty. If yes, return False.
    - Pop the top element from the stack.
    - Check whether the opening bracket matches the closing bracket.
    - If they don't match, return False.
5. After traversing the complete string, check whether the stack is empty.
    - Empty stack → True.
    - Non-empty stack → False.
'''
