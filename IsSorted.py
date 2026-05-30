class Solution:
    def isSorted(self, nums):
        num = nums.copy()
        for i in range(len(nums)):
            for j in range(len(nums)-1):
                if nums[j] > nums[j+1]:
                    nums[j],nums[j+1] = nums[j+1],nums[j]
        return num == nums

class Solution:
    def check(self, nums):
        count = 0
        n = len(nums)
        for i in range (n):
            if nums[i] > nums[(i+1) % n]:
                count+=1
        return count <= 1