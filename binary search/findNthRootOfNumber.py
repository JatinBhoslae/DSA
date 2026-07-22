class Solution:
    def NthRoot(self, n, m):
        for i in range(1, m + 1):
            if i ** n == m:
                return i
        return -1

# This is Brute Force Approch having Time Complexity is O(n)

class Solution:
    def NthRoot(self, n, m):
        low = 0
        high = m
        
        while low <= high:
            mid = (low + high) // 2
            if mid ** n == m:
                return mid
            elif mid ** n < m:
                low = mid + 1
            else:
                high = mid - 1
        return -1

# Now this is required O(logn) Time Complexity and better version of above
'''
Given two numbers N and M, find the Nth root of M.  X^N == M --> Find X
The Nth root of a number M is defined as a number X such that when X is raised to the power of N, it equals M. 
If the Nth root is not an integer, return -1.

Example 1
Input: N = 3, M = 27
Output: 3
Explanation: The cube root of 27 is equal to 3.

Example 2
Input: N = 4, M = 69
Output:-1
Explanation: The 4th root of 69 does not exist. So, the answer is -1.
'''
