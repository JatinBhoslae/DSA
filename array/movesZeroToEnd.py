class Solution(object):
    def moveZeroes(self, nums):
        k = 0
        for i in range (len(nums)):
            if nums[i] != 0:
                nums[k], nums[i] = nums[i],nums[k]
                k+=1
        return nums

s = Solution()
nums = [1,0,3,4,0,0,2,3,4]
print(s.moveZeroes(nums))

'''
Two pointer approach
start with k = 0
We have to check that given number is zero or not 
enter in the condition if the given number is not the zero 
and swap the number with k th position index with current position 
and inc k by one
'''

# One pointer (i) → traverses the array
# One pointer (k) → tracks position to place next non-zero
# k start with the zero
# non-zero → swap with k → k++