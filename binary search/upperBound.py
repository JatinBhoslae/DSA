class Solution():
    def upperBound(self, nums, target):
        n = len(nums)
        low = 0
        high = n - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] > target:
                n = mid
                high = mid - 1
            else:
                low = mid + 1
        return n 

# The upper bound of target is defined as the smallest index such that value at that index is greater than a given key.
# If no such index is found, return the size of the array.