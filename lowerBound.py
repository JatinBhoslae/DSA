class Solution():
    def lowerBound(self, nums, target):
        ans = len(nums)
        low = 0
        high = ans - 1
        while low <= high :
            mid = (low + high) // 2
            if nums[mid] >= target:
                high = mid - 1
                ans = mid
            else:
                low = mid + 1
                
        return ans
                
# Lower bound means The lower bound algorithm finds the first and smallest index 
# in a sorted array where the value at that index is greater than or equal to a given key i.e. x.
# If no such index is found, return the size of the array.
# Lower Bound → nums[mid] >= target → Store mid → Go Left

'''
For what is first
Example 
arr = [1,2,4,4,4,5,7]
x = 4

Elements satisfying:
>= 4

are:
Index 2 → 4
Index 3 → 4
Index 4 → 4
Index 5 → 5
Index 6 → 7

Many indices satisfy the condition.
But lower bound returns the first one:
2
because index 2 is the smallest index.
'''
