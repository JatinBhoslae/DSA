class Solution(object):
    def maxSubArray(self, nums):
        max_sum = nums[0]
        curr_sum = nums[0]
        for i in range(1,len(nums)):
            if curr_sum + nums[i] > nums[i]:
                curr_sum = curr_sum + nums[i]
            else :
                curr_sum =  nums[i]
            # curr_sum = max(curr_sum+nums[i],nums[i])
            # max_sum = max(curr_sum, max_sum)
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
cur_sum = max(nums[i], cur_sum + nums[i]).  If the current element nums[i] is greater than (cur_sum + nums[i]) then assign
nums[i] to the cur_sum or not then just add nums[i] in the cur_sum.
We have to decide whether start of new sub array or extended current sub array
max_sum = max(max_sum, cur_sum) . In this we just check which one is greater max_sum or cur_sum and then just assign it to max_sum
'''
