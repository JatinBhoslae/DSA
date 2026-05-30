class Solution(object):
    def leaders(self, nums):
        n = len(nums)
        max_right = nums[-1]
        result = [nums[-1]]
        
        for i in range(n-2, -1, -1):
            if nums[i] > max_right:
                result.insert(0,nums[i])
                max_right = nums[i]
        return result

'''
Logic

First save rightmost element in result --> rightmost element is always leader then,
start from right  --> n - 2
check if nums[i] > max_right if yes then insert nums[i] at zeroth position
keep max_right as nums[i] to check further elements

right max → start from right -> compare → update
'''

