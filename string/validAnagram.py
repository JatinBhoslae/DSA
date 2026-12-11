# Uses only one dict

class Solution(object):
    def isAnagram(self, s, t):

        # If lengths are different, they cannot be anagrams
        if len(s) != len(t):
            return False

        # Dictionary to store character frequencies
        dict1 = {}

        # Count frequency of each character in string s
        for i in s:
            if i in dict1:
                dict1[i] += 1
            else:
                dict1[i] = 1
            
            # Instead of above if-else we can write this single line 
            # dict1[i] = dict1.get(i, 0) + 1

        # Decrease frequency using characters from string t
        for i in t:

            # If character is not present in dictionary,
            # strings cannot be anagrams
            if i not in dict1:
                return False

            # Decrease the frequency of the character
            dict1[i] -= 1

        # Check whether all character frequencies are zero
        return all(value == 0 for value in dict1.values())


# Taking input
s = input("Enter first string: ")
t = input("Enter second string: ")

# Create object and call function
obj = Solution()
result = obj.isAnagram(s, t)

# Print result
print(result)

'''
Given two strings s and t, determine whether t is an anagram of s.

Two strings are anagrams if:
- Both contain exactly the same characters.
- Each character has the same frequency.
- The order of characters can be different.

Example 1:
Input: s = "anagram' , t = "nagaram"
Output: True

Example 2:
Input: s = "rat" , t = "car"
Output: False

## Logic / Approach - #! We use a Dictionary (Hash Map) - Frequency Counting Approach.

1. First, compare the lengths of both strings. If they differ, return False.

2. Create an empty dictionary to store character frequencies.

3. Traverse string s and count the frequency of each character.

4. Traverse string t and check whether each character exists in the dictionary.
5. If a character doesn't exist, return False.
6. If it exists, decrease its frequency by 1.

7. Finally, use all() to check whether every frequency is zero.

8. If all frequencies are zero, return True; otherwise, return False.

Important code lines:
    # dict1[i] += 1         --> Increases the frequency when a character is already present.

    # dict1[i] -= 1         --> Decreases the frequency when the character appears in the second string.

    # return all(value == 0 for value in dict1.values())        --> Checks whether all character frequencies have become zero.
'''


# Approch
# 1.First compare the length of s and t. If they are different, they cannot be anagrams.
# 2.Create a freq dictionary and count every character from s using freq.get(char, 0) + 1.
# 3.Traverse string t and check whether each character exists in freq.
# 4.Decrease the count for every matching character using freq[char] -= 1.
# 5.If a character is missing or its count becomes negative, return False.
# 6.If all characters match correctly, return True.

# Use extra dict
class Solution(object):   
    def isAnagram(self, s, t):
        smp = {}    # Dict for s string
        tmp = {}    # Dict for t string

        for char in s:          # Traverse through s string
            if char in smp:     # Check char present in smp or not
                smp[char] += 1  # If yes then inc value 
            else:
                smp[char] = 1   # If not then set value 1

        for char in t:          # Traverse through t string 
            if char in tmp:     # Check char present in tmp or not
                tmp[char] += 1  # If yes then inc value
            else:
                tmp[char] = 1   # If not then set value 1

        if smp == tmp:      # Check both smp and tmp are equal or not
            return True     # If yes then return True
        else:
            return False    # If not then return False

# Check whether two strings are anagrams, 
# meaning they contain exactly the same characters with the same frequencies, regardless of their order.

# Approch
# 1.Create two dictionaries, smp for s and tmp for t, to store the frequency of each character.
# 2.Traverse string s and update smp by increasing the count of each character.
# 3.Traverse string t and update tmp in the same way.
# 4.Compare smp and tmp. If both dictionaries are equal, the strings have the same characters with the same frequencies, 
# so return True; otherwise, return False.

'''
Valid Anagram

Given two strings s and t, return true if t is an anagram of s, and false otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false
'''
