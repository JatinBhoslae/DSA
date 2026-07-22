class Solution(object):
    def leaders(self, nums):
        n = len(nums)
        max_right = nums[-1]    # For checking with current and right elemens
        result = [nums[-1]]     # Store last element in result
        
        for i in range(n-2, -1, -1):        # start with second last element (n-2)
            if nums[i] > max_right:     
                result.insert(0,nums[i])    # Insert at the start of the array always as such all elemnts inc pointer by 1
                max_right = nums[i]         # Change new right most element
        return result
s = Solution()
print(s.leaders(nums=[1, 2, 5, 3, 1, 2]))
'''
Logic

First save rightmost element in result --> rightmost element is always leader then,
start from right  --> n - 2
check if nums[i] > max_right if yes then insert nums[i] at zeroth position
keep max_right as nums[i] to check further elements

right max → start from right -> compare → update

Given an integer array nums, return a list of all the leaders in the array.
we have to select elements from the array which statisfy the condition that it greater than all the right elements
What is a Leader?
An element is a leader if:
It is strictly greater than every element to its right.
The last element is always a leader because there is nothing to its right.
The elements in the leader array must appear in the order they appear in the nums array.

Example 1
Input: nums = [1, 2, 5, 3, 1, 2]
Output: [5, 3, 2]
Explanation:
2 is the rightmost element, 3 is the largest element in the index range [3, 5], 
5 is the largest element in the index range [2, 5]

Example 2
Input: nums = [-3, 4, 5, 1, -4, -5]
Output: [5, 1, -4, -5]
Explanation:
-5 is the rightmost element, -4 is the largest element in the index range [4, 5], 
1 is the largest element in the index range [3, 5] and 5 is the largest element in the range [2, 5]
'''


