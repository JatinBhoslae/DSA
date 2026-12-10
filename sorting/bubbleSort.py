class Solution(object):
    def bubbleSort(self,nums):
        n = len(nums)
        for i in range(n):
            for j in range(n-i-1):
                if nums[j] > nums[j+1]:
                    nums[j],nums[j+1] = nums[j+1],nums[j]
        return nums

'''
## Logic / Approach - Bubble Sort
1. Start by calculating the total number of elements using n = len(nums).
2. Use an outer loop to control the number of passes. It runs n times.
3. Use an inner loop to compare adjacent elements. Its range decreases after every pass because the largest element reaches its correct position at the end.
    # Important line:
    # for j in range(n-i-1):
4. Compare the current element with the next element.
    if nums[j] > nums[j+1]:
5. If the current element is greater than the next element, swap their positions.
6. Repeat until all elements are sorted in ascending order.
7. Return the sorted array.
'''
