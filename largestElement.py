class Solution:
    def secondLargestElement(self, nums):
        large = nums[0] 
        for i in range (1,len(nums)):
            if nums[i]>large:
                large = nums[i]
        return large