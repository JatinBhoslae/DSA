# class Solution:
    # def isSorted(self, nums):
    #     num = nums.copy()
    #     for i in range(len(nums)):
    #         for j in range(len(nums)-1):
    #             if nums[j] > nums[j+1]:
    #                 nums[j],nums[j+1] = nums[j+1],nums[j]
    #     return num == nums

class Solution:
    def check(self, nums):
        count = 0
        n = len(nums)
        for i in range (n):
            if nums[i] > nums[(i+1) % n]:
                count+=1
        return count <= 1

s = Solution()
print(s.check(nums=[6,2,3,4,5]))

# In this it compare nums[i] with nuns[i+1 % n] 
# % n -> if i exceeds than array element size
# If nums[i] is greater than nums[i+1 % n] then it inc count cz it breaks condition of sorted array
# If order breaks at most one time that mean "The array is sorted and rotated"
# Which result in return that is if count <= 1 then True -> Array is sorted or roatated
# and if count is > 1 then False -> Array is not sorted or roatated