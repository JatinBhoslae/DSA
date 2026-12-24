
class Solution(object):
    def sortArrayByParity(self, nums):
        left = 0  # Start pointer from the beginning
        right = len(nums) - 1  # Start pointer from the end

        while left < right:  # Continue until both pointers meet or cross

            if nums[left] % 2 == 0:  # If the left element is already even
                left += 1  # Move left forward because this element is correctly placed

            elif nums[right] % 2 == 1:  # If the right element is already odd
                right -= 1  # Move right backward because this element is correctly placed

            else:  # Left is odd and right is even
                nums[left], nums[right] = nums[right], nums[left]  # Swap them to put even on the left and odd on the right
                left += 1  # Move left forward after placing the even number
                right -= 1  # Move right backward after placing the odd number

        return nums  # Return the rearranged original array


# TCS NQT-style input
nums = list(map(int, input().split()))  # Read space-separated numbers
obj = Solution()  # Create an object of the Solution class
print(*obj.sortArrayByParity(nums))  # Print the rearranged array

'''
Rearrange the array so that:
- All even numbers appear before odd numbers.
- The relative order of even and odd numbers is maintained in this approach.
For example, [3, 1, 2, 4] becomes [2, 4, 3, 1].

## Logic / Approach

1. Initialize left at index 0 and right at the last index.

2. Run a loop while left < right.

3. if the left element is even, it is already in the correct position, so move left forward.
5. elif the right element is odd, it is already in the correct position, so move right backward.
6. else neither condition is true, the left element is odd and the right element is even.

7. Swap these two elements to place them in their correct positions.
8. Move both pointers towards the center.

9. Return the modified array.
'''



class Solution(object):
    def sortArrayByParity(self, nums):
        result = []  # Create an empty list to store even and odd numbers

        for i in nums:  # Traverse all elements in the original list
            if i % 2 == 0:  # Check whether the number is even
                result.append(i)  # Add even number to the result list
        
        for i in nums:  # Traverse the original list again
            if i % 2 == 1:  # Check whether the number is odd
                result.append(i)  # Add odd number after all even numbers
        
        return result  # Return the new list with evens followed by odds


# TCS NQT-style input
nums = list(map(int, input().split()))  # Read space-separated numbers
obj = Solution()  # Create an object of the Solution class
print(*obj.sortArrayByParity(nums))  # Print the result as space-separated numbers
