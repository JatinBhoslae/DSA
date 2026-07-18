class Solution(object):
    def largestOddNumber(self, num):
        """
        :type num: str
        :rtype: str
        """
        result = "" # To store largest odd number, At start assign "" i.e empty string, If no odd number presnt in string then return ""
        i = len(num) - 1    # Start with right and goes to left cz we have to check number is odd or even and that is check with the help of last number
        while i >= 0 :  # condition to check input is over or not
            if int(num[i]) % 2 == 0:    # current number is even so go to left, 
                # use int(num[i]) cz given input is in string and % operator cannot work on string so first convert string into int
                i -= 1
            else:       # curr number is odd that we find largest number 
                result = num[0:i+1] # store in result from 0th index to curr index which is odd
                break   # we got largest odd number so break the loop
        return result

# Approch
# 1.stat with result string and assign "" i.e empty string and store in i var len(num) -1 to itterate right to left
# 2.Use while loop to enuse inpute is over or not 
# 3.check num[i] is divisible with 2 or not and before that convert string into int by using int()
# 4.If it is divisible by 2 then dec i and if not divisible by 2 that mean we got largest odd number
# 5.Assign new string in result thats start from 0 and end with current ith position and also break the loop
# 6.If we did'nt get odd number then it simply restuns odd result i.e resut = ""


# find the rightmost odd digit and return everything from the beginning up to that digit.

'''
Largest Odd Number in String

You are given a string num, representing a large integer. 
Return the largest-valued odd integer (as a string) that is a non-empty substring of num, 
or an empty string "" if no odd integer exists.
A substring is a contiguous sequence of characters within a string.

Example 1:
Input: num = "52"
Output: "5"
Explanation: The only non-empty substrings are "5", "2", and "52". "5" is the only odd number.

Example 2:
Input: num = "4206"
Output: ""
Explanation: There are no odd numbers in "4206".

Example 3:
Input: num = "35427"
Output: "35427"
Explanation: "35427" is already an odd number.
'''
