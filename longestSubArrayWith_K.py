class Solution:
    def longestSubarray(self, nums, k):
        nums.sort()
        count = 0
        for i in range(len(nums)):
            if k > 0 and k >= nums[i]:
                k -= nums[i]
                count += 1
        if k > 0:
            return 0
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
