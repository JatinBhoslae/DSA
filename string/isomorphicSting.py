
class Solution(object):
    def isIsomorphic(self, s, t):

        # If lengths are different, strings cannot be isomorphic
        if len(s) != len(t):
            return False

        # Store mapping from s -> t
        dict1 = {}

        # Store reverse mapping from t -> s
        dict2 = {}

        # Traverse both strings simultaneously
        for i in range(len(s)):

            # Check if s[i] is already mapped to a different character
            if s[i] in dict1 and dict1[s[i]] != t[i]:
                return False

            # Check if t[i] is already mapped from a different character
            if t[i] in dict2 and dict2[t[i]] != s[i]:
                return False

            # If both characters are new, store their mappings
            if s[i] not in dict1 and t[i] not in dict2:
                dict1[s[i]] = t[i]
                dict2[t[i]] = s[i]

        # No mapping conflicts found
        return True


# Taking input
s = input("Enter first string: ")
t = input("Enter second string: ")

# Create object and call function
obj = Solution()
result = obj.isIsomorphic(s, t)

# Print result
print(result)


'''
Given two strings s and t, determine whether they are isomorphic.
Two strings are isomorphic if every character in s can be replaced by a character in t, while maintaining a consistent one-to-one mapping.

Example:
s = "egg"t = "add"

Output:
True

Mapping:
- e → a
- g → d
- g → d (existing mapping, consistent)

## Logic / Approach - We use two hash maps (dictionaries).

1. First, check whether both strings have equal lengths.
    1.1 make two dict to store mapping one from s -> t and other is t -> s

2. Traverse both strings using the same index.

3. Check whether the character from s already exists in dict1 and If yes, verify its mapping. as both char is same or not if not directly return False
    # - ## if s[i] in dict1 and dict1[s[i]] != t[i]

4. Check whether the character from t already exists in dict2. If yes, verify its reverse mapping.
    # - ## if t[i] in dict2 and dict2[t[i]] != s[i]

5. If both characters are new, store their mappings in both dictionaries.

6. If no conflict occurs, return True.
'''