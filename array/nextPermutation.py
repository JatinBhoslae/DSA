
class Solution(object):
    def nextPermutation(self, nums):
        n = len(nums)

        # Step 1: Find the breakpoint from right to left
        i = n - 2

        while i >= 0 and nums[i] >= nums[i+1]:
            i -= 1

        # Step 2: Find the smallest number greater than breakpoint
        j = n - 1

        if i >= 0:
            while nums[i] >= nums[j]:
                j -= 1

            # Swap breakpoint with the next greater number
            nums[i], nums[j] = nums[j], nums[i]

        # Step 3: Reverse the suffix to get the smallest arrangement
        left = i + 1
        right = n - 1

        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

        return nums

s = Solution()
print(s.nextPermutation(nums = [1,2,3,6,5,4]))
'''

## Given an array of integers, rearrange it into the next lexicographically greater permutation.
- If a greater permutation exists, modify the array to form the next smallest greater permutation.
- If the array is already in descending order (the largest permutation), rearrange it into ascending order (the smallest permutation).
- Modify the array in-place.


## Logic 
1. Traverse the array from right to left and find the first index i where nums[i] < nums[i+1]. This is called the breakpoint. using nums[i] >= nums[i+1]
2. If a breakpoint is found, traverse from the right side and find the first element greater than nums[i]. using nums[i] >= nums[j]
3. Swap nums[i] with that element to make the permutation slightly greater.
4. Reverse the elements after index i to arrange the remaining elements in ascending order. This gives the smallest possible next permutation.
5. If no breakpoint is found (i == -1), reverse the entire array to get the smallest permutation.

1. Find break point (i) i = n - 2 
for break point check i >= 0 and nums[i] >= nums[i+1] if this is true then i-- and  if condition false then we got the breakpoint
2. If exists → find next greater (j) and swap j = n - 1
for greater number first check i >= 0 for the given array is in decreasing order and then next check
nums[j] <= nums[i] if this is true then j-- and not then we got just higer number than nums[i]
3. Reverse right part
assign left = i + 1 and right = n - 1 and do swapping until left < right and after swapping inc left by one and dec right by one 
'''
'''
Index: 0 1 2 3 4 5
Value: 1 2 3 6 5 4
n = 6

1. i = n - 2 = 6 - 2 = 4, i = 4  --> To move second last index
check, nums[i] >= nums[i+1]
nums[4] >= nums[5], 5 >=4 True
i = 4 - 1 = 3
nums[3] >= nums[4], 6 >= 5 True
i = 3 - 1 = 2
nums[2] >= nums[3], 3 >= 6 False 
so now we get breakpoint at i = 2

2. j = n - 1 = 6 - 1 = 5, j = 5  --> To move last index
i >= 0 True  --> It proved breakpoint is found or not , If no breakpoint found that mean number having higher permutation , no greater is present 
In This case we return smallest number from that numbers
Now we have to find just bigger number than the breakpoint
check nums[j] <= nums[i], nums[5] <= nums[2] , 4 <= 3  False
so we get breakpoint at j = 5
and swapped the number 
nums[i], nums[j] = nums[j], nums[i]
nums[2], nums[5] = nums[5], nums[2], 3, 4 = 4, 3
Index: 0 1 2 3 4 5
value: 1 2 4 6 5 3

3. left = i + 1 = 2 + 1 = 3
right = n - 1 = 6 - 1 = 5
check, while left < right , 3 < 5 --> True
nums[left], nums[right] = nums[right], nums[left]
nums[3], nums[5] = nums[5], nums[3], 6,3 = 3,6
Index: 0 1 2 3 4 5
value: 1 2 4 3 5 6
left = 3 + 1 = 4
right = 5 - 1 = 4
check left < right , 4 < 4 --> False
'''
