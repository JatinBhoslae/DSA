class Solution(object):
    def reverseWords(self, s):
        result = []     # string is immutable thats why use result = [] not string = ""
        i = len(s) - 1  # To itrate right to left

        while i >= 0:   # Continue until we've scanned the entire string
            while i >= 0 and s[i] == " ":   # To skip spaces , while removed all spces , if removed only one space
                i -= 1

            if i < 0:   # String end 
                break

            end = i     # store end cz already we check in above for loop there is no space if no mean their is character

            while i >= 0 and s[i] != " ":   # skip all betweeb char when gets space after char that mean last char was start of the word
                i -= 1

            start = i + 1   # currenly i are at space so we want start char so store i + 1

            result.append(s[start:end+1])   # store result in array from start to end + 1
            #ex.s = "the sky is the blue"
            # after last iteration it store as ["blue","is","sky","the"]

        return " ".join(result) # we have to return a result in string and join() joins the all element from the array
        # " ".join() in " " use to seprate every element by space " "

# Approch
'''
1.Use while loop to ensure i >= 0
2.Skip all spaces by using while 
3.check string is over or not by using if i <0
4.store end cz already skip all the spaces before word start
5.now we want start so skip char and serach space if we find spce then right of space mean i + 1 is start, store start
6.append result 
7.join all elements from the array and add space between two word  
'''

'''Reverse Words in a String

Given an input string s, reverse the order of the words.
A word is defined as a sequence of non-space characters. The words in s will be separated by at least one space.
Return a string of the words in reverse order concatenated by a single space.
Note that s may contain leading or trailing spaces or multiple spaces between two words. 
The returned string should only have a single space separating the words. Do not include any extra spaces.

Example 1:
Input: s = "the sky is blue"
Output: "blue is sky the"

Example 2:
Input: s = "  hello world  "
Output: "world hello"
Explanation: Your reversed string should not contain leading or trailing spaces.

Example 3:
Input: s = "a good   example"
Output: "example good a"
Explanation: You need to reduce multiple spaces between two words to a single space in the reversed string.
'''