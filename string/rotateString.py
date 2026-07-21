class Solution(object):
    def rotateString(self, s, goal):
        """
        :type s: str
        :type goal: str
        :rtype: bool
        """
        for i in range(len(s)):     # This for loop for the number of rotation, len(s) times rotation will occur 
            temp = s[i:] + s[:i]    # Actual rotation logic
            # Here temp extra keyword is used to don't change existing s sting , if s will change then it affect the further roation
            if temp == goal:    # After every roration it check it matching with goal
                return True

        return False    # If after all roation string temp is not get matched with goal then it return false
    
# They want you to check whether goal can be formed by rotating string s any number of times. 
# If any rotation of s equals goal, return True; otherwise return False.

# Approch
# 1.Use for loop for do all possible number times of ration
# 2.Use extra temp variable to save result which occure after raotion
# 3.check temp is maching with goal or nor if yes return True
# 4.At last after all possible rotaion and still string is not matching with goal then return False

'''
Rotate String

Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.
A shift on s consists of moving the leftmost character of s to the rightmost position.

For example, if s = "abcde", then it will be "bcdea" after one shift.

Example 1:
Input: s = "abcde", goal = "cdeab"
Output: true

Example 2:
Input: s = "abcde", goal = "abced"
Output: false
'''
