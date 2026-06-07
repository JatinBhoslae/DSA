class Solution(object):
    def nextPermutation(self, nums):
        n = len(nums)

        i = n - 2
        while i >= 0 and nums[i] >= nums[i+1]:
            i -= 1

        j = n - 1
        if i >= 0:
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        left = i + 1
        right = n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

'''
1. Find break point (i) i = n - 2 
for break point check i >= 0 and nums[i] >= nums[i+1] if this is true then i-- and  if condition false then we got the breakpoint
2. If exists → find next greater (j) and swap j = n - 1
for greater number first check i >= 0 for the given array is in decreasing order and then next check
nums[j] <= nums[i] if this is true then j-- and not then we got just higer number than nums[i]
3. Reverse right part
assign left = i + 1 and right = n - 1 and do swapping until left < right and after swapping inc left by one and dec right by one 
'''