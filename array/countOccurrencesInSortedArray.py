class Solution:
    def countOccurrences(self, arr, target):
        low = 0
        high = len(arr) - 1
        count = 0
        first = -1
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] == target:
                first = mid
                high = mid - 1
            elif arr[mid] > target:
                high = mid - 1
            else :
                low = mid + 1

        if first == -1:
            return count
        
        for i in range(first,len(arr)):
            if arr[i] == target:
                count += 1
            else:
                break
        return count 

class Solution():
    def countOccurrences(self, arr, target ):
        low = 0
        high = len(arr) - 1
        first = -1
        
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] == target:
                first = mid
                high = mid - 1
            elif arr[mid] > target:
                high = mid - 1
            else :
                low = mid + 1
        
        if first == -1:
            return 0
        
        low = 0
        high = len(arr) - 1
        
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] == target:
                last = mid
                low = mid + 1
            elif arr[mid] > target:
                high = mid - 1
            else :
                low = mid + 1
        
        return last - first + 1 

# You are given a sorted array of integers arr and an integer target. 
# Your task is to determine how many times target appears in arr.
# Return the count of occurrences of target in the array.
'''
Find first last occuernce index and then return last - first + 1
'''
