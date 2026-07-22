class Solution(object):
    def removeDuplicates(self, nums):
        n = len(nums)
        if n == 0:
            return 0
        k = 1
        for i in range (1,n):
            if nums[i] != nums[i-1]:
                nums[k]=nums[i]
                k +=1
        return k,nums
# Given a sorted array nums, remove duplicates in-place such that each element appears only once.
# Return the new length k and modify the first k elements of nums to be the unique values.
s = Solution()
print(s.removeDuplicates([2,2,5,6,7,7,9,12,12]))
# Output - (6, [2, 5, 6, 7, 9, 12, 9, 12, 12])

'''
Use two pointers:

i → scan array
k → position for next unique element

If current = previous → move it forward.
If current != previous → enter into loop replce kth position index number with current position index number.
and inc k += 1

'''
