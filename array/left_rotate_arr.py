class Solution:
    def rotateArrayByOne(self, nums):
        n = len(nums)
        first = nums[0]
        for i in range (1,n):
            nums[i-1] = nums [i]
        nums[n-1] = first
        return nums

s = Solution()
nums = [2,3,4,5,6]
print(s.rotateArrayByOne(nums))

'''
First saves the first element in temp location
and then svaed the elments in its privous location
nums[i-1] = nums[i]  and at last position saved the first element that saved in temp location
'''
