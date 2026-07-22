class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        for i in range(n):
            for j in range (n):
                if nums[i] < nums[j]:
                    nums[i],nums[j] = nums[j],nums[i]
        return nums

class Solution(object):
    def sortColors(self, nums):
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 2:
                nums[mid],nums[high] = nums[high],nums[mid]
                high -= 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid],nums[low] = nums[low], nums[mid]
                mid += 1 
                low += 1

'''
Use 3 pointers:

low → place for 0  
mid → current element  
high → place for 2  

While mid <= high:

nums[mid] == 0 → swap(low, mid) → low++, mid++
nums[mid] == 1 → mid++
nums[mid] == 2 → swap(mid, high) → high--
'''
