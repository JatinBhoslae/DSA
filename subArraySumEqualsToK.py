class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        mp = {0:1}
        count = 0
        prefix_sum = 0
        for i in range(len(nums)):
            prefix_sum += nums[i]
            if prefix_sum - k in mp:
                count += mp[prefix_sum - k]
            mp[prefix_sum] = mp.get(prefix_sum,0) + 1

        return count 


# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.
# A subarray is a contiguous non-empty sequence of elements within an array.
'''                         mp = {value, occuernce}
First assign mp one zero as mp = {0:1} --> when prefix sum gets equal to k
use count for counting how many subarray
and prefix_sum for compare with k
then use for loop to iterate over an array
every time prefix sum will update as --> prefix_sum += nums[i]
now if prefix_sum - k get value that are required to full fill goal and 
if that value is already stored in mp then we can acheive goal by using that number
and inc count now count also inc --> if that number present multiples times then count also inc that times
now at last store that prefix sum with the value and count +1 in the mp
mp = {0:1, 1:1}
mp[prefix_sum] = mp.get(prefix_sum,0) + 1
2 = mp.get(2,0) + 1
mp.get(2,0) it produce result 0 , cz 2 elment not in mp  so 0 + 1 = 1
it stored as mp = {0:1, 1:1 , 2:1}
'''

'''
Example 1:
Input: nums = [1,1,1], k = 2
Output: 2

Example 2:
Input: nums = [1,2,3], k = 3
Output: 2
'''
