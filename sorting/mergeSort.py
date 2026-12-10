class Solution(object):
    def mergeSort (self, nums):
        # Base condition: one element is already sorted.
        if len(nums) <= 1:
            return nums
        
        # Find the middle position.
        mid = len(nums) // 2
        
        # Divide the array into two halves.
        left = self.mergeSort(nums[:mid])
        right = self.mergeSort(nums[mid:])
        
        # Merge both sorted halves.
        return self.merge(left, right)
    
    def merge (self, left, right):
        
        result = []
        i = 0
        j = 0
        
        # Compare elements from both halves.
        while i < len(left) and j < len(right):
            
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            
            else:
                result.append(right[j])
                j += 1
        
        # Add remaining elements.
        result.extend(left[i:])
        result.extend(right[j:])

        return result

# ---------------- INPUT CODE ----------------

# Take the number of elements.
n = int(input("Enter number of elements: "))

# Take array elements and convert them into integers.
nums = list(map(int, input("Enter elements: ").split()))

# Call Merge Sort.
s = Solution()
sorted_arr = s.mergeSort(nums)

# Print the sorted array.
print("Sorted array:", sorted_arr)

'''
Merge Sort is a sorting algorithm that sorts an array by repeatedly dividing it into smaller halves until each half contains one element.

Then it merges those smaller parts in sorted order until we get one completely sorted array.

## Logic / Approach
1. First, check whether the array contains zero or one element. If yes, return it because it is already sorted.
2. Find the middle index using len(arr) // 2.
3. Divide the array into two halves using slicing.
4. Call mergeSort() recursively on the left half.
5. Call mergeSort() recursively on the right half.
6. Once both halves are sorted, pass them to the merge() function.
7. Inside merge(), compare the first available elements of both halves.
8. Add the smaller element to result and move its pointer forward.
9. Continue until one half becomes empty.
10. Use extend() to add all remaining elements from the other half.
11. Return the merged sorted array.
'''
