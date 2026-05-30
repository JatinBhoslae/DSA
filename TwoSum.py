class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if target == nums[i] + nums[j]:
                    return [i , j]
        return []

class Solution(object):
    def twoSum(self, nums, target):
        n = len(nums)
        mp = {}
        for i in range(n):
            diff = target - nums[i]

            if diff in mp:
                return [mp[diff],i]

            mp[nums[i]] = i 
        return []
'''
Use HashMap (value → index)

For each element:
diff = target - nums[i]
If diff exists in map →  answer found
Else → store current number in map with the current position 
'''
