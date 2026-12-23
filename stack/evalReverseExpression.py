
class Solution(object):
    def evalRPN(self, tokens):
        stack = []  # Stores numbers and intermediate results

        for i in tokens:  # Traverse every token from left to right

            if i == "+":  # Check if current token is addition
                num1 = stack.pop()  # Pop the second operand
                num2 = stack.pop()  # Pop the first operand
                stack.append(num2 + num1)  # Perform addition and push result

            elif i == "-":  # Check if current token is subtraction
                num1 = stack.pop()  # Pop the second operand
                num2 = stack.pop()  # Pop the first operand
                stack.append(num2 - num1)  # Subtract in correct order and push result

            elif i == "/":  # Check if current token is division
                num1 = stack.pop()  # Pop the divisor
                num2 = stack.pop()  # Pop the dividend
                result = abs(num2) // abs(num1)  # Divide positive values to avoid floor division issues

                if (num2 < 0) != (num1 < 0):  # Check if exactly one operand is negative
                    result = -result  # Make result negative to truncate towards zero

                stack.append(result)  # Push division result

            elif i == "*":  # Check if current token is multiplication
                num1 = stack.pop()  # Pop the second operand
                num2 = stack.pop()  # Pop the first operand
                stack.append(num2 * num1)  # Multiply and push result

            else:
                stack.append(int(i))  # Convert token into integer and push it

        return stack[-1]  # Return the final evaluated result


# TCS NQT-style input
tokens = input().split()  # Read tokens separated by spaces
solution = Solution()
print(solution.evalRPN(tokens))  # Print final result

'''
You are given an array of strings tokens representing an arithmetic expression in Reverse Polish Notation (RPN).
You need to evaluate the expression and return its final integer result.

In RPN:
- Operators come after their operands.
- Numbers are pushed into a stack.
- When an operator appears, pop two numbers and perform the operation.
- Push the result back into the stack.

Example:
["2", "1", "+", "3", "*"]

Evaluation:
1. Push 2.
2. Push 1.
3. Encounter +: pop 1 and 2, calculate 2 + 1 = 3.
4. Push 3.
5. Encounter 3: push another 3.
6. Encounter *: pop 3 and 3, calculate 3 x 3 = 9.
Final answer = 9.

## Logic / Approach

1. Create an empty stack to store numbers and intermediate results.

2. Traverse the tokens array from left to right.

3. If the current token is a number, convert it into an integer and push it into the stack.

4. If the current token is an operator, pop two elements from the stack:
    - First popped element is num1 (right operand).
    - Second popped element is num2 (left operand).
    
5. If the operator is +, add both numbers and push the result.
6. If the operator is -, subtract num1 from num2 and push the result.
7. If the operator is *, multiply both numbers and push the result.
8. If the operator is /, divide num2 by num1. Use absolute values for integer division, then apply the correct sign to ensure truncation towards zero.

9. Continue until all tokens are processed.

10. Finally, only one element remains in the stack. Return stack[-1].

'''
