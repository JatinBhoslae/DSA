class Solution:
    def LargestElement(self, nums):
        large = nums[0] 
        for i in range (1,len(nums)):
            if nums[i]>large:
                large = nums[i]
        return large
    
s = Solution()
print(s.LargestElement(nums=[3,5,2,6,6,7,2]))