class Solution():
    def getFloorAndCeil(self, nums, x):
        n = -1     
        m =  -1
        low = 0
        high = len(nums) - 1
        
        if not nums:
            return -1, -1
        while low <= high:
            mid = (low + high) // 2
            
            if nums[mid] == x:
                return nums[mid],nums[mid]
            
            elif nums[mid] > x:
                high = mid - 1
                m = mid
            else:
                low = mid + 1
                n = mid

        if n == - 1:
            return -1, nums[m]
        if m == -1:
            return nums[n], -1
        return nums[n],nums[m]

s = Solution()
print(s.getFloorAndCeil(nums = [3, 4, 4, 7, 8, 10],x = 20))

# n = floor index
# m = ceil index
'''
nums[mid] > x
↓
Possible Ceil
m = mid
Go Left

nums[mid] < x
↓
Possible Floor
n = mid
Go Right

Example 1
Input : nums =[3, 4, 4, 7, 8, 10], x= 5
Output: 4 7
Explanation: The floor of 5 in the array is 4, and the ceiling of 5 in the array is 7.
Example 2
Input : nums =[3, 4, 4, 7, 8, 10], x= 8
Output: 8 8
Explanation: The floor of 8 in the array is 8, and the ceiling of 8 in the array is also 8.
'''
