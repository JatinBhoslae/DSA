class Solution(object):
    def smallestDivisor(self, nums, threshold):
        """
        :type nums: List[int]
        :type threshold: int
        :rtype: int
        """
        low = 1
        high = max(nums)
        ans = high

        while low <= high:
            mid =(low + high) // 2
            total = 0

            for num in nums:
                total += (num + mid - 1 ) // mid
            if total <= threshold:
                high = mid - 1
                ans = mid 
            else:
                low = mid + 1
        return ans
        
# You are given an array of numbers and a limit value.

# Your task is to choose a small positive integer divisor 
# such that when every number in the array is divided by it (and each result is rounded up to the nearest integer), 
# the sum of all these rounded results is as small as possible but still does not exceed the given limit (threshold).

'''
Given an array of integers nums and an integer threshold, we will choose a positive integer divisor, 
divide all the array by it, and sum the division's result. 
Find the smallest divisor such that the result mentioned above is less than or equal to threshold.

Each result of the division is rounded to the nearest integer greater than or equal to that element. 
(For example: 7/3 = 3 and 10/2 = 5).
The test cases are generated so that there will be an answer.

Example 1:
Input: nums = [1,2,5,9], threshold = 6
Output: 5
Explanation: We can get a sum to 17 (1+2+5+9) if the divisor is 1. 
If the divisor is 4 we can get a sum of 7 (1+1+2+3) and if the divisor is 5 the sum will be 5 (1+1+1+2). 

Example 2:
Input: nums = [44,22,33,11,1], threshold = 5
Output: 44
'''
'''
This question is smilar to koko eating bananas
start with low = 1 , cz we want positive integer divisor , zero not possible it give infinity
high is max(nums) 
and initiated ans with high i.e. max(nums), cz if ans is not modified by the mid
'''
