
class Solution(object):
    def frequencySort(self, s):

        # Dictionary to store character frequencies
        dict1 = {}

        # Store the final sorted string
        result = ""

        # Count frequency of each character
        for i in s:
            if i in dict1:
                dict1[i] += 1
            else:
                dict1[i] = 1
        
        # we can replce if-else by using this single line
        # dict1[i] = dict1.get(i, 0) + 1

        # Sort characters based on frequency (highest first)
        sorted_dict = sorted(dict1, key=dict1.get, reverse=True)

        # Repeat each character according to its frequency
        for i in sorted_dict:
            result += i * dict1[i]

        return result


# Taking input
s = input("Enter a string: ")

# Call the function
obj = Solution()
print(obj.frequencySort(s))

##---------------------------------------------------------------------------------------##

# The problem asks you to rearrange the characters of a string so that characters with higher frequencies appear first. 
# First, count how many times each character appears using a dictionary. 
# Then, sort the character-frequency pairs in descending order of frequency and build the result by repeating each character according to its count

'''
Given a string s, sort its characters in decreasing order based on their frequency.
Characters with higher frequencies must appear before characters with lower frequencies.

Example:
Input: s= "tree"

Output: "eetr"

Explanation:
- e appears 2 times.
- t appears 1 time.
- r appears 1 time.
So e comes first.

## Logic / Approach - #! Use Dict to count freq and then sort it and reassign to result acc to its freq

1. Create a dictionary to count the frequency of every character.
    1.1 and delacre one variable to store result 

2. Traverse string s and count the frequency of each character.

3. Use sorted() on the dictionary keys.
4. Use key=dict1.get to sort based on character frequencies.
5. Use reverse=True to arrange frequencies from highest to lowest.
    and final store in dew dict
    ##! sorted_dict = sorted(dict1, key = dict1.get, reverse = True)

5. Traverse the sorted characters.
6. Multiply each character by its frequency and append it to the result.

7. Return the final string.
'''
