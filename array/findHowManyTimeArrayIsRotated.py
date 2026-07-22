class Solution():
    def findKRotation(self, nums):
        for i in range(len(nums-1)):
            if nums[i] > nums[i+1]:
                return i+1
        return 0

s = Solution()
print(s.findKRotation(nums = [4, 5, 6, 7, 0, 1, 2, 3]))

# Time Complexity --> O(n)
# We are checking just where it breaks the condition of nums[i] > nums[i+1]

class Solution():
    def findKRotation(self, nums):
        
        low = 0
        high = len(nums) - 1
        
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid
        return low

# Time complexity --> O(logn)
# It same like find minimum element in rotated sorted array just instread of element we just returning that index
#Rotation Count
    #   =
# Index of Minimum Element