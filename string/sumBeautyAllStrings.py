class Solution(object):
    def beautySum(self, s):
        """
        :type s: str
        :rtype: int
        """
        result = 0                  # result is use to cal sum of total beauty
        for i in range(len(s)):     # for i in range(len(s)):
            freq = [0] * 26         # Create a frequency array, 26 lowercase English letters --> [0, 0, 0, 0, ..., 0]  --> reset freq
                                    # index 0 → a
                                    # index 1 → b
                                    # index 2 → c
                                    # ...
                                    # index 25 → z
            ##### freq = {} # By using hashmap
            for j in range(i,len(s)):   # j moves from the starting index toward the end --> Expand Substring
                freq[ord(s[j]) - ord('a')] += 1 
                                        # ord('c') - ord('a')
                                        # = 99 - 97
                                        # = 2.   --> so, freq of 2 is inc by 1
                                        ##### freq[s[j]] = freq.get(s[j], 0) + 1
                # if s[j] in freq:
                    # freq[s[j]] += 1
                # else:
                    # freq[s[j]] = 1
                maximum = max(freq)                         # count maximum freq
                minimum = min(x for x in freq if x > 0 )    # count minimum freq but it must grater than 0
                # maximum = max(freq.values())
                # minimum = min(freq.values())
                result += (maximum - minimum)
        return result


# Find the sum of the beauty of every substring, 
# where beauty = highest character frequency − lowest non-zero character frequency.

# Apprich 
# 1.declare var result to count sum of total beauty
# 2.Fix a starting index i, --> after outer loop delcare the array to count freq of char
# 3.expand the substring using j 
# 4.by using freq[ord(s[j]) - ord('a')] += 1 update the feq of each char
# 5.update the frequency array for each new character, 
# 6.then count maximum and minimum by using maximum = max(freq)
# 7.and minimum = min(x for x in frew if x > 0) --> minimum freq must gretaer than 0
# 8.calculate the beauty
# 9.add it to the total.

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
