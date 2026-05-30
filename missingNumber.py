class Solution:
    def missingNumber(self, nums):
        nums.sort()
        n = len(nums)
        for i in range(n):
            if nums[i] != i:
                return i
        return n
            
class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expected = n*(n+1)//2
        actual = sum(nums)
        return expected - actual
    
class Solution:
    def missingNumber(self, nums):
        nums.sort()

        for i in range(len(nums)-1):
            if nums[i+1] - nums[i] != 1:
                return nums[i] + 1
