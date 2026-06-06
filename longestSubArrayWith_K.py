class Solution:
    def longestSubarray(self, nums, k):
        nums.sort()
        count = 0
        for i in range(len(nums)):
            if k > 0 and k >= nums[i]:
                k -= nums[i]
                count += 1
        if k > 0:
            return 0    # This condition becomes true if capacity not fully use 
        return count

s = Solution()
print(s.longestSubarray([2,4,3,5,6,4,1],100))

class Solution():
    def longestSubarray(self, nums ,k):
        count = 0
        max_count = 0 
        for i in range(len(nums)):
            if k > 0 and k >= nums[i]:
                k -= nums[i]
                count += 1
                if count > max_count:
                    max_count = count
        if k > 0:
            return 0
        return max_count

s = Solution()
print(s.longestSubarray([2,4,3,5,6,4,1],10))

class Solution:
    def longestSubarray(self, nums, k):
        prefix_sum = 0
        max_len = 0
        mp = {}
        start = -1
        end = -1

        for i in range(len(nums)):
            prefix_sum += nums[i]

            if prefix_sum == k:
                max_len = i + 1
                start = 0
                end = i
            
            if prefix_sum not in mp:
                mp[prefix_sum] = i

            if (prefix_sum-k) in mp:
                length = i - mp[prefix_sum-k]
                if length > max_len:
                    max_len = length
                    start = mp[prefix_sum - k] + 1
                    end = i
        return max_len, nums[start:end+1]

s = Solution()
print(s.longestSubarray([2,4,3,5,6,4,1],10))

# Gives array nums of size n and interger k , We have to find the length of the longest sub-array that sums equals to k and if no such sub-array then return 0
'''Example 1
Input: nums = [10, 5, 2, 7, 1, 9],  k=15
Output: 4
Explanation:
The longest sub-array with a sum equal to 15 is [5, 2, 7, 1], which has a length of 4. 
This sub-array starts at index 1 and ends at index 4, and the sum of its elements (5 + 2 + 7 + 1) equals 15. 
Therefore, the length of this sub-array is 4.
Example 2
Input: nums = [-3, 2, 1], k=6
Output: 0
Explanation:
There is no sub-array in the array that sums to 6. 
Therefore, the output is 0.'''