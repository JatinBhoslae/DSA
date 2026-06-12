class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        low = 0
        high = len(nums) - 1
        first = -1
        
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                first = mid
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
                
        if first == -1:
            return -1,-1
        
        last = first
        for i in range(first+1,len(nums)):
            if nums[i] == target:
                last = i 
            else:
                break

        return [first, last]

s = Solution()
print(s.searchRange(nums = [1,3,4,4,4,6,8,9], target= 4))

class Solution(object):
    def searchRange(self, nums, target):
        low = 0
        high = len(nums) - 1
        first = -1
        
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                first = mid
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        
        if first == -1:
            return -1,-1
        
        low = 0
        high = len(nums) - 1
        last = -1

        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                last = mid
                low = mid + 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

        return [first, last]

s = Solution()
print(s.searchRange(nums = [1,3,4,4,4,6,8,9], target= 4))

# First find first target index and then last target index
# In both when we got nums[mid] == target then do not return just simply do
# For first --> high = high - 1
# For last ---> low  = low + 1
# And if target not found then for this use first variable as -1 at start and check after one while loop
# If first is -1 that mean we target element is not present so retun -1,-1 

# find the starting and ending position of a given target value.
# If target is not found in the array, return [-1, -1].

'''
Example 1:
Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
Example 2:
Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]
Example 3:
Input: nums = [], target = 0
Output: [-1,-1]
'''
