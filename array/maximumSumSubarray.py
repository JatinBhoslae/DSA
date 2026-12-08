class Solution(object):
    def maxSubArray(self, nums):
        curr_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            curr_sum += nums[i]

            # Start a new subarray if current element is greater
            if nums[i] > curr_sum:
                curr_sum = nums[i]

            # Update maximum sum found so far
            if curr_sum > max_sum:
                max_sum = curr_sum

        return max_sum
    
    
class Solution(object):
    def maxSubArray(self, nums):
        max_sum = nums[0]
        curr_sum = nums[0]

        start = 0
        end = 0
        temp_start = 0 # for subarray

        for i in range(1,len(nums)):
            if curr_sum + nums[i] < nums[i]:
                curr_sum =  nums[i]
                temp_start = i  # For store temporary starting index
            else :
                curr_sum +=  nums[i]
            # curr_sum = max(curr_sum+nums[i],nums[i])
            # max_sum = max(curr_sum, max_sum)          # Shortcut 
            if curr_sum > max_sum:
                max_sum = curr_sum
                start = temp_start    # To store curr permanant starting index
                end = i               # To store curr permanant last indedx

        return max_sum , nums[start:end+1]

s = Solution()
print(s.maxSubArray(nums = [-2, -3, -7, -2, -10, -4]))
'''
Given an integer array nums, find the contiguous subarray (containing at least one element) that has the maximum sum and return that sum.

Example:
Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]Output: 6

Explanation:
The subarray [4, -1, 2, 1] has the maximum sum.
4 + (-1) + 2 + 1 = 6

## Logic 
1. Initialize curr_sum and max_sum with the first element of the array because the subarray must contain at least one element.
2. Traverse the array starting from index 1 using a for loop.
3. Add the current element nums[i] to curr_sum to extend the existing subarray.
4. Check whether the current element alone is greater than the current subarray sum.
5. If yes, update curr_sum = nums[i] because starting a new subarray gives a larger sum.
6. Compare curr_sum with max_sum to check whether we have found a new maximum sum.
7. If curr_sum is greater, update max_sum = curr_sum.
8. Repeat these steps until the entire array is traversed.
9. Finally, return max_sum, which contains the maximum subarray sum.

cur_sum = max(nums[i], cur_sum + nums[i]).  If the current element nums[i] is greater than (cur_sum + nums[i]) then assign
nums[i] to the cur_sum or not then just add nums[i] in the cur_sum.
We have to decide whether start of new sub array or extended current sub array
max_sum = max(max_sum, cur_sum) . In this we just check which one is greater max_sum or cur_sum and then just assign it to max_sum
'''
