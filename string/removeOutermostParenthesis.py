class Solution(object):
    def removeOuterParentheses(self, s):
        result = []     # string is immutable thats why use result = [] not string = ""
        balance = 0     # use to count "(" and ")" "(" -> +1 and ")" -> -1

        for char in s:  # process every character from left to right.
            if char == "(": # current character is an opening parenthesis
                balance += 1    # inc balance
                if balance > 1:     # if balance is more than 1 then append it
                    result.append(char) # if bal is 1 that mean its first opening bracket and it also become outermost bracket
                    # and if bal is 2 or more than 2 that mean its inner bracket 
            else:       # current char is ")"
                balance -= 1    # dec balance
                if balance > 0:     # if balance is more than 0 then append it
                    result.append(char) # if bal is 0 that mean its last closing bracket and it also become outermost bracket
                    # and if bal is 1 or more than 1 that mean its inner bracket 
                    # cz input is always valid parenthesis

        return "".join(result)

# Take input from the user
s = input("Enter a parentheses string: ")

# Create an object of Solution class
obj = Solution()

# Call the function and print the result
print("After removing outer parentheses:", obj.removeOuterParentheses(s))

# Approch
# 1.First start with result array to store ans and balance variable to count parenthesis where "(" -> +1 and ")" -> -1
# 2.Use for loop to itrate from left to right
# 3.If input is "(" then inc bal and bal is greater than 1 then append it becomes inner bracket
# 4.If input is ")" then dec bal and bal is greater than 0 then append it becomes inner bracket 
# 5.At last join array elemnet by using join method "".join(result) with no space betwenn elements

# Remove the outermost pair of parentheses from every primitive valid parentheses group, 
# and return the remaining parentheses joined together.

# A primitive valid parentheses string is a valid parentheses string 
# that cannot be divided into two or more smaller non-empty valid parentheses strings.

'''
Remove Outermost Parentheses

A valid parentheses string is either empty "", "(" + A + ")", or A + B, 
where A and B are valid parentheses strings, and + represents string concatenation.
For example, "", "()", "(())()", and "(()(()))" are all valid parentheses strings.
A valid parentheses string s is primitive if it is nonempty, 
and there does not exist a way to split it into s = A + B, with A and B nonempty valid parentheses strings.
Given a valid parentheses string s, consider its primitive decomposition: s = P1 + P2 + ... + Pk, 
where Pi are primitive valid parentheses strings.
Return s after removing the outermost parentheses of every primitive string in the primitive decomposition of s.

Example 1:

Input: s = "(()())(())"
Output: "()()()"
Explanation: 
The input string is "(()())(())", with primitive decomposition "(()())" + "(())".
After removing outer parentheses of each part, this is "()()" + "()" = "()()()".

Example 2:
Input: s = "(()())(())(()(()))"
Output: "()()()()(())"
Explanation: 
The input string is "(()())(())(()(()))", with primitive decomposition "(()())" + "(())" + "(()(()))".
After removing outer parentheses of each part, this is "()()" + "()" + "()(())" = "()()()()(())".

Example 3:
Input: s = "()()"
Output: ""
Explanation: 
The input string is "()()", with primitive decomposition "()" + "()".
After removing outer parentheses of each part, this is "" + "" = "".

'''
