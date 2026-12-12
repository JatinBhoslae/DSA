
class Solution(object):
    def beautySum(self, s):
        """
        :type s: str
        :rtype: int
        """

        # Stores the sum of beauty of all substrings
        result = 0

        # Generate every possible starting index
        for i in range(len(s)):

            # Store character frequencies for the current substring
            freq = {}

            # Extend the substring from index i towards the right
            for j in range(i, len(s)):

                # Increase the frequency of the current character
                freq[s[j]] = freq.get(s[j], 0) + 1

                # Find the maximum character frequency
                max_freq = max(freq.values())

                # Find the minimum character frequency
                # Only characters present in the substring are stored
                min_freq = min(freq.values())

                # Calculate beauty and add it to the final result
                result += max_freq - min_freq

        # Return the sum of beauty of all substrings
        return result


# Take input from the user
s = input("Enter a string: ")

# Create an object of Solution class
obj = Solution()

# Call the function and print the result
print("Sum of Beauty:", obj.beautySum(s))



# Find the sum of the beauty of every substring, 
# where beauty = highest character frequency − lowest non-zero character frequency.

'''
## Logic / Approach

1. Initialize result = 0 to store the sum of beauty values of all substrings.

2. Use an outer for loop to select every possible starting index i of a substring.

3. For every new starting index, create an empty dictionary freq to store the frequency of characters.
    #! freq = {}
4. Use an inner for loop starting from i to extend the substring towards the right.
    #! for j in range(i, len(s)):
5. For every character s[j], increase its frequency in the dictionary. If the character is not present, start its frequency from 1.
    #! freq[s[j]] = freq.get(s[j], 0) + 1

6. After adding the character, calculate the maximum frequency using max(freq.values()).
7. Calculate the minimum frequency using min(freq.values()). Since the dictionary stores only characters present in the current substring, zero frequencies are automatically ignored.

8. Calculate the beauty of the current substring by subtracting minimum frequency from maximum frequency.
    #! max_freq - min_freq
    
9. Add this beauty to result.

10. Continue extending the substring until the end of the string. Then move to the next starting index and repeat.
11. After checking every possible substring, return result.
'''


'''
Sum of Beauty of All Substrings

The beauty of a string is the difference in frequencies between the most frequent and least frequent characters.
For example, the beauty of "abaacc" is 3 - 1 = 2.
Given a string s, return the sum of beauty of all of its substrings.

Example 1:
Input: s = "aabcb"
Output: 5
Explanation: The substrings with non-zero beauty are ["aab","aabc","aabcb","abcb","bcb"], each with beauty equal to 1.

Example 2:
Input: s = "aabcbaa"
Output: 17
'''
