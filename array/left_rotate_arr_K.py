class Solution:
    def rotateArray(self, nums, k: int) :
        n = len(nums)
        k = k % n
        nums.reverse()
        nums[-k:] = nums[-k:][::-1]
        nums[:-k] = nums[:-k][::-1]
        return nums
s = Solution()
print(s.rotateArray([1,2,3,4,5,6], 2))

class Solution:
    def rotateArray(self, nums, k: int) :
        n = len(nums)
        k = k % n
        nums[:] = nums[k:] + nums[:k]
        return nums
s = Solution()
print(s.rotateArray([1,2,3,4,5,6,7], 3))

''' 
nums = [1,2,3,4,5,6,7], k = 3
n = 7
k = 3 % 7 = 3
nums = [7,6,5,4,3,2,1]
nums[-3:] = nums[-3:][::-1]
nums = [7,6,5,4,1,2,3]
nums[:-3] = nums[:-3][::-1]
nums = [4,5,6,7,1,2,3]
'''