class Solution(object):
    def findMin(self, nums):
        low = 0 
        high = len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > nums[high]:  # It make sure minimum number is to right side or ratation point to the right side
                low = mid + 1
            else:
                high = mid      # mid could be the minimum or minimum is to the left of mid
        return nums[low]        # also works for nums[high]
    
'''
Suppose an array of length n sorted in ascending order is rotated between 1 and n times. For example, the array nums = [0,1,2,4,5,6,7] might become:

[4,5,6,7,0,1,2] if it was rotated 4 times.
[0,1,2,4,5,6,7] if it was rotated 7 times.
Notice that rotating an array [a[0], a[1], a[2], ..., a[n-1]] 1 time results in the array [a[n-1], a[0], a[1], a[2], ..., a[n-2]].

Given the sorted rotated array nums of unique elements, return the minimum element of this array.

You must write an algorithm that runs in O(log n) time.
'''
'''
nums = [4,5,6,7,0,1,2]
low = 0
high = len(nums) - 1 = 6

First Iteration
mid = (low + high) // 2
mid = (0 + 6) // 2
    = 3
nums[mid] = 7
nums[high] = 2
Check: if nums[mid] > nums[high]:
                7   >  2
✅ True
What does this mean?
If: nums[mid] > nums[high]
then minimum cannot be on the left side.
Because:
4 5 6 7 | 0 1 2
      ^
     mid
The rotation point (minimum) is somewhere to the right.
So:
low = mid + 1
low = 3 + 1 = 4

Second Iteration
[0,1,2]
low = 4
high = 6
mid = (4 + 6) // 2
    = 5
nums[mid] = 1
nums[high] = 2
Check: 1 > 2
❌ False
What does False mean?
It means:
mid could be the minimum
or
minimum is to the left of mid
So we cannot discard mid.
Therefore: high = mid
not: high = mid - 1
hight = mid = 5

Third Iteration
[0,1]
low = 4
high = 5
mid = (4 + 5) // 2
    = 4
nums[mid] = 0
nums[high] = 1
Check: 0 > 1
❌ False
So: high = mid
    high = 4
    Loop Ends --[>] low < high --> 4 < 4 --> No
Now: low = 4
     high = 4
so just return nums[low] or nums[high]
i.e. 0

return numd[mid] --> not always work cz when low get update and in next step loop gets end on that time mid contain past value
'''
