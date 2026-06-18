class Solution(object):
    def findPeakElement(self, nums):
        low = 0
        high = len(nums) - 1

        while low < high:       # cz we want only one element, Possible IndexError
            mid = (low + high) // 2
            if nums[mid] < nums[mid + 1]:
                low = mid + 1   # Peak element present at the right side
            else:
                high = mid      # Peak element can be left side or itself mid
        return low

s = Solution()
print(s.findPeakElement(nums = [1,4,2,4,1]))
print(s.findPeakElement(nums = [1,3,2,4,1]))
print(s.findPeakElement(nums = [1,4,4,2]))
print(s.findPeakElement(nums = [1,5,2,3,4]))

# A peak element is an element that is strictly greater than its neighbors.

''' 
Given a 0-indexed integer array nums, find a peak element, and return its index. 
If the array contains multiple peaks, return the index to any of the peaks.
You may imagine that nums[-1] = nums[n] = -∞. In other words, 
an element is always considered to be strictly greater than a neighbor that is outside the array.
You must write an algorithm that runs in O(log n) time.

Example 1:
Input: nums = [1,2,3,1]
Output: 2
Explanation: 3 is a peak element and your function should return the index number 2.

Example 2:
Input: nums = [1,2,1,3,5,6,4]
Output: 5
Explanation: Your function can return either index number 1 where the peak element is 2, 
or index number 5 where the peak element is 6.
'''
'''

1. We check nums[mid] < nums[mid + 1]
If this true that mean we are increasing slope, that mean peak element present in right side
--> so update --> low = mid + 1
2.if nums[mid] > nums[mid + 1]
That mean we are in decreasig slope, thats mean in left side or mid element can be peak
--> so update --> high = mid
3. When loop condition get fails i.e. low < high
so in this case, we get low == high
so, both are pointing to peak element 
return index of that element 
i.e. return low or return high
'''

# If there are multiple peaks, this algorithm returns any one peak, not necessarily the first or the highest peak.
