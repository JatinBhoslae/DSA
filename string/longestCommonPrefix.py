class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prefix = strs[0]    # first string as the reference string
        minimum = min(len(s) for s in strs) # This finds the length of the shortest string
        # And till length of the shortest string loop will run
        # Because the common prefix cannot be longer than the shortest string
            
        for i in range(minimum):    # This checks each character position one by one in a string.
            for j in range(1,len(strs)):       # This checks all strings except the first one, Because the first string is already stored in prefix
                if prefix[i] != strs[j][i]:    # Now 1st character of prefix is check first character of every string
                    return prefix[:i]          # As soon as character is not matched with prefix[i] then it returns prefix till last time matched with all strings
    # If char is get matched with every string then it now check next char and this will coninue till length of minimun string

        return prefix[0:minimum]    # At end it return minumum length string means string is matched will all character of minimum length string
    
# They want you to find the longest starting part (prefix) that is common to all strings in the given array. 
# If no characters are common, return an empty string "".

# Approch
# 1.Store 1st string in variable from the strs array
# 2.Use nested for loop , Outer for travesed each character in a string --> outer loop will run till minimum lenght of string present in the array
# 3.Inner will use for travsed to string in a array --> inner loop will run from 1 to number of string present in the array -->starts from 1 cz we already store 1st element in the prefix variable
# 4.Now first checked 0th positon (first element) string with all string of 0th position character if matched will all string then it check for 1st char then 2nd char so on..
# 5.If char get unmathced with any string then it return prefix till last position when it match with all string positon char as prefix[:i] --> exclude i
# 6.At last return prefix[:i] means, its completly matched with minimum lenght of string

'''
Longest Common Prefix

Write a function to find the longest common prefix string amongst an array of strings.
If there is no common prefix, return an empty string "".

Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"

Example 2:
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
'''


