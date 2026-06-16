class Solution():
    def search(self, nums, target):
        n = len(nums)
        
        low = 0
        high = n - 1
        
        while low<= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[low] <= nums[mid]:
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                else :
                    low = mid + 1
            else:
                if nums[low] <= target <= nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1 
                    
            
        return -1
    
s = Solution()
print(s.search(nums=[6,1,2,3,4,5],target = 3))

# Search target in a rotated sorted array
# and return its index in O(log n).
'''
Normal Binary Search:
Whole array sorted

1. Check mid. nums[mid] == target ? return mid

2. Left sorted? --> nums[low] <= nums[mid] 
    Yes -> target in left? --> nums[low] <= target < nums[mid]
        Yes -> go left --> high = mid - 1
        No  -> go right --> low = low + 1

3. Right sorted? 
    Yes -> target in right? --> nums[mid] < target <= nums[high]  # We can also check target in left same like step 2
        Yes -> go right --> low = low + 1
        No  -> go left --> high = mid - 1
'''
