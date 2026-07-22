class Solution():
    def search(self, nums, target):
        low = 0
        high = len(nums) - 1
        
        while low <= high :
            mid = (low + high) // 2
            if nums[mid] == target:
                return True
            
            if nums[low] == nums[mid] == nums[high]:  # For duplicate values
                low = low + 1
                high = high - 1
                
            elif nums[low] <= nums[mid]:
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1
            
            else:
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1
        return False
    
# Advanced version of above problem just in this nums does not having disnict values so due to that hard to say which part is sorted left or right
# For this just we chek if nums[low] == nums[mid] == nums[high] then we just inc low and dec high