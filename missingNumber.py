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

# from 0 to n number array is given from which any one number is missing between 0 to n
# We have to return that missing number 
# by using sort function time complexity is becomes O(nlogn) and space complexity O(1)

# If thir are restrication like dont use sort function then use formulas 
# excepted = n*(n+2) // 2 --> Sum of first n natural number 
# actual = sum(nums)
# and return expected - actual 