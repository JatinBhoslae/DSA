
def roman_to_int(s):
    roman_map = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50, 
        'C': 100, 'D': 500, 'M': 1000
    }           # This dictionary maps every Roman symbol to its numeric value.
    
    total = 0   # This variable stores the final answer

    for i in range(len(s)): # This ensure it will run till end of the string
        if  i+1 < len(s) and roman_map[s[i]] < roman_map[s[i+1]]:   # i+1 < len(s) it check whether its last char or not if this is not present then for the last char it gives index error
            # In roman_map[s[i]] < roman_map[s[i+1]] it will check curret char is less than next char roman value
            # If yes then acc to rules, less value char get minus from the next char value
            total = total - roman_map[s[i]]     
        else:
            total = total + roman_map[s[i]]     # And if next char is not greater than current char value then it simply add the value from roman_map
    return total

# Example Input
number = input("Enter a Roman number : ").upper()
digit =  roman_to_int(number)
print(digit)

# Take input from the user
s = input("Enter a Roman numeral: ")

# Create an object of Solution class
obj = Solution()

# Call the function and print the result
print("Integer value:", obj.romanToInt(s))

# The goal is to convert the Roman numeral into an integer.

'''
## Logic / Approach

1. Create a dictionary roman_map to store each Roman character and its corresponding integer value.
2. Initialize total = 0 to maintain the final converted number.

3. Traverse the string using range(len(s)). We use indexes because we need to compare the current character with the next character.
4. Check whether the next character exists using i + 1 < len(s). This prevents an index-out-of-range error.

5. If the current character's value is smaller than the next character's value, subtract the current value from total.
    #! total -= roman_map[s[i]]
6. Otherwise, add the current character's value to total.
    #! total += roman_map[s[i]]

7. Continue until all characters are processed, then return total.

'''
'''
Roman to Integer

Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.

Symbol       Value
I             1
V             5
X             10
L             50
C             100
D             500
M             1000

For example, 2 is written as II in Roman numeral, just two ones added together. 
12 is written as XII, which is simply X + II. 
The number 27 is written as XXVII, which is XX + V + II.

Roman numerals are usually written largest to smallest from left to right. 
However, the numeral for four is not IIII. Instead, the number four is written as IV. 
Because the one is before the five we subtract it making four. 
The same principle applies to the number nine, which is written as IX. 
There are six instances where subtraction is used:

I can be placed before V (5) and X (10) to make 4 and 9. 
X can be placed before L (50) and C (100) to make 40 and 90. 
C can be placed before D (500) and M (1000) to make 400 and 900.
Given a roman numeral, convert it to an integer.

Example 1:
Input: s = "III"
Output: 3
Explanation: III = 3.

Example 2:
Input: s = "LVIII"
Output: 58
Explanation: L = 50, V= 5, III = 3.

Example 3:
Input: s = "MCMXCIV"
Output: 1994
Explanation: M = 1000, CM = 900, XC = 90 and IV = 4.
'''
