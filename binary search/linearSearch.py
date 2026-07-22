class Solution:
    def linearSearch(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1

s = Solution()
print(s.linearSearch([8,6,56,8,9,34,9,5,6,"jatin"], "jatin"))    
