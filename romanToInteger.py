
def roman_to_int(s):
    roman_map = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50, 
        'C': 100, 'D': 500, 'M': 1000
    }
    total = 0
    for i in range(len(s)):
        if  i+1 < len(s) and roman_map[s[i]] < roman_map[s[i+1]]:
            total = total - roman_map[s[i]]
        else:
            total = total + roman_map[s[i]]
    return total
number = input("Enter a Roman number : ").upper()
digit =  roman_to_int(number)
print(digit)