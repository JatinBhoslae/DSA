
class Solution(object):
    def subArrayRanges(self, nums):

        def nge(nums):
            stack = []
            result = [len(nums)] * len(nums)  # If NGE doesn't exist, we will use len(nums)

            for i in range(len(nums)):
                while stack and nums[stack[-1]] <= nums[i]:  # Current element is the next greater or equal element
                    result[stack.pop()] = i  # Store the current index as NGE

                stack.append(i)  # Store current index for future comparison

            return result

        def pge(nums):
            stack = []
            result = []

            for i in range(len(nums)):
                while stack and nums[stack[-1]] <= nums[i]:  # Remove smaller or equal elements
                    stack.pop()

                if not stack:
                    result.append(-1)  # No previous greater element
                else:
                    result.append(stack[-1])  # Store previous greater element index

                stack.append(i)  # Store current index

            return result

        def pse(nums):
            stack = []
            result = []

            for i in range(len(nums)):
                while stack and nums[stack[-1]] >= nums[i]:  # Remove greater or equal elements
                    stack.pop()

                if not stack:
                    result.append(-1)  # No previous smaller element
                else:
                    result.append(stack[-1])  # Store previous smaller element index

                stack.append(i)  # Store current index

            return result

        def nse(nums):
            stack = []
            result = [len(nums)] * len(nums)  # If NSE doesn't exist, we will use len(nums)

            for i in range(len(nums)):
                while stack and nums[stack[-1]] >= nums[i]:  # Current element is the next smaller or equal element
                    result[stack.pop()] = i  # Store the current index as NSE

                stack.append(i)  # Store current index for future comparison

            return result

        prev_smaller = pse(nums)  # Find previous smaller element indices
        next_smaller = nse(nums)  # Find next smaller element indices

        prev_greater = pge(nums)  # Find previous greater element indices
        next_greater = nge(nums)  # Find next greater element indices

        minimum_sub = 0  # Stores sum of minimums of all subarrays
        maximum_sub = 0  # Stores sum of maximums of all subarrays

        for i in range(len(nums)):
            left_mini = i - prev_smaller[i]  # Number of choices to extend left for minimum
            right_mini = next_smaller[i] - i  # Number of choices to extend right for minimum

            left_great = i - prev_greater[i]  # Number of choices to extend left for maximum
            right_great = next_greater[i] - i  # Number of choices to extend right for maximum

            minimum_sub += left_mini * right_mini * nums[i]  # Add current element's minimum contribution
            maximum_sub += left_great * right_great * nums[i]  # Add current element's maximum contribution

        result = maximum_sub - minimum_sub  # Range sum = sum of maximums - sum of minimums
        return result


# TCS NQT-style input
nums = list(map(int, input().split()))  # Read array elements
solution = Solution()
print(solution.subArrayRanges(nums))  # Print final answer

'''
You are given an integer array nums.
You need to find the range of every possible contiguous subarray and calculate their total sum.

Range of a subarray:
Range = Maximum - Minimum
For example: nums = [1, 2, 3]

All possible subarrays:
Subarray	Maximum	    Minimum	    Range
[1]	        1	        1	        0
[2]	        2	        2	        0
[3]	        3	        3      	    0
[1,2]	    2	        1   	    1
[2,3]	    3	        2   	    1
[1,2,3]	    3	        1	        2

Total = 0 + 0 + 0 + 1 + 1 + 2 = 4.

## Logic / Approach

1. First, we calculate the Previous Smaller Element (PSE) index for every element using a monotonic increasing stack.
2. Then, we calculate the Next Smaller Element (NSE) index for every element using a monotonic increasing stack.
3. PSE and NSE help us determine how many subarrays consider the current element as their minimum.
4. Calculate the left and right choices for every element:
    - Left choices = current index - PSE index.
    - Right choices = NSE index - current index.
5. Multiply left choices, right choices, and the current element to calculate its contribution to the sum of subarray minimums.

6. Next, calculate the Previous Greater Element (PGE) and Next Greater Element (NGE) indices using monotonic decreasing stacks.
7. PGE and NGE help us determine how many subarrays consider the current element as their maximum.
8. Calculate the left and right choices for maximum contributions using PGE and NGE.
9. Multiply left choices, right choices, and the current element to calculate its contribution to the sum of subarray maximums.
10. Finally, subtract the sum of minimums from the sum of maximums.
    #! Answer = MaximumSum - MinimumSum
'''

