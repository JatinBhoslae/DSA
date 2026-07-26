# Uses only one dict
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):        # Different lengths mean they cannot be anagrams
            return False

        freq = {}                   # Store the frequency of each character in s

        for char in s:              # Count characters in s
            freq[char] = freq.get(char, 0) + 1

        for char in t:              # Check characters in t
            if char not in freq:    # Character does not exist in s
                return False        # It means in t string some or any char is not present but that present in s string

            freq[char] -= 1         # Match one occurrence of this character, then reduce the value by 1
                                    # At the end for anagram in freq dict all the value of char must 0, get cancel with each other

            if freq[char] < 0:      # t contains this character more times than s
                return False

        # Both strings contain the same characters
        # with the same frequencies
        return True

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
