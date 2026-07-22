class Solution:
    def floorSqrt(self, n: int) -> int:
        low = 0
        high = n
        ans = 0
        
        while low <= high:
            mid = (low + high) // 2
            if mid * mid == n:      # verify perfect square root -->ex. 6 * 6 = 36 == n
                return mid      
            elif mid * mid < n: 
                low = mid + 1       # mid * mid is less than n, that mean sq root is grater number
                ans = mid           # If we dont get sq root then floor value will be return, it update every time better value
            else:
                high = mid - 1      # mid * mid is greater than n, that mean sq root is smaller element
        return ans 

s = Solution()
print(s.floorSqrt(36))
print(s.floorSqrt(28))
print(s.floorSqrt(1))
print(s.floorSqrt(0))

# Given a positive integer n. Find and return its square root. 
# If n is not a perfect square, then return the floor value of sqrt(n).
'''
Example 1
Input: n = 36
Output: 6
Explanation: 6 is the square root of 36.

Example 2
Input: n = 28
Output: 5
Explanation: The square root of 28 is approximately 5.292. So, the floor value will be 5.
'''



class Solution:
    def floorSqrt(self, nums, n):
        low = 0
        high = len(nums) - 1
        temp = 0
        while low <= high:
            mid = (low + high) // 2 
            if nums[mid] * nums[mid] == n:
                return nums[mid]
            elif nums[mid] * nums[mid] < n:
                low = mid + 1
                temp = mid
            else:
                high = mid - 1
        return nums[temp]

