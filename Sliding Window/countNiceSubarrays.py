#----------------Using one pass - use extra while loop to count leading even number which also valid subarray----------------#
class Solution(object):
    def numberOfSubarrays(self, nums, k):

        left = 0
        right = 0
        count = 0
        odd_count = 0
        prefix_sum = 0

        while right < len(nums):

            # Check whether the current element is odd.
            # If it is odd, increase the odd_count because
            if nums[right] % 2 == 1:
                odd_count += 1

                # A new odd number has entered the window.
                # Previous leading even numbers cannot be used
                # Therefore, reset prefix_sum.
                prefix_sum = 0

            # If the window contains more than k odd numbers,
            # it is invalid. Move the left pointer forward
            # until the window contains at most k odd numbers.
            while odd_count > k:

                # If the element being removed is odd,
                # decrease the odd_count.
                if nums[left] % 2 == 1:
                    odd_count -= 1

                # Remove the leftmost element from the window.
                left += 1

            # If the window contains exactly k odd numbers,
            # check whether there are even numbers at its beginning.
            # Skipping these even numbers creates additional
            # valid subarrays with exactly k odd numbers.
            while odd_count == k and nums[left] % 2 == 0:

                # Move left forward to skip the leading even number.
                left += 1

                # Each skipped even number gives one extra
                # possible starting position for a valid subarray.
                prefix_sum += 1

            # prefix_sum represents extra starting positions.
            # +1 represents the current window itself.
            if odd_count == k:
                count += prefix_sum + 1

            # Expand the window by moving right forward.
            right += 1

        # Return the total number of subarrays containing exactly k odd numbers.
        return count


# Take array input separated by spaces.
nums = list(map(int, input("Enter array: ").split()))

# Take the required number of odd elements.
k = int(input("Enter k: "))

# Create an object and call the function.
obj = Solution()
print("Number of nice subarrays:", obj.numberOfSubarrays(nums, k))


'''
## Logic / Approach

1. Initialize sliding window
- left and right represent window boundaries.
- odd_num tracks odd numbers.
- count stores valid subarrays.
- prefix_sum use to handle starting even numbers

2. Expand the window   - Traverse the array untill right < len(nums)
"Move right forward"->(At last) and increase odd_num whenever the current element is odd.

3. Maintain the window
If the number of odd elements exceeds k, then first check leftmost element is odd or even,if odd then dec odd_count  
move left forward until the window becomes valid again.

4. When odd_count == k and leftmost number is even (in while)
skip leading even numbers. Each skipped even number creates one additional valid starting position.
inc prefix_sum and then move left pointer 

5. Count all possible subarrays ending at the current right.
#! count += prefix_sum + 1
    - prefix_sum = additional valid starting positions.
    - 1 = the current window itself.

6. Move right forward and repeat.

7. Return final count 
'''

#----------------Using Two pass - make one seprate def to count subarray of atmost k--------------#

class Solution(object):
    def numberOfSubarrays(self, nums, k):

        # Function to count subarrays having at most k odd numbers
        def subarray(nums, k):

            left = 0
            right = 0
            count = 0
            odd_count = 0

            while right < len(nums):

                # Increase odd count if current element is odd
                if nums[right] % 2 == 1:
                    odd_count += 1

                # Shrink window if odd count exceeds k
                while odd_count > k:

                    # Check leftmost number is odd or even , and if even then dec odd_count
                    if nums[left] % 2 == 1:
                        odd_count -= 1
                    # Remove the leftmost odd number from the window
                    left += 1

                # Count all valid subarrays ending at right
                count += (right - left + 1)

                right += 1          # Inc window size

            return count

        # Exactly k = At most k - At most (k-1)
        return subarray(nums, k) - subarray(nums, k - 1)


# Input
nums = list(map(int, input().split()))
k = int(input())

# Create Solution object and print answer
obj = Solution()
print(obj.numberOfSubarrays(nums, k))

'''
Given an array and an integer k, find the total number of contiguous subarrays containing exactly k odd numbers.

Example:
nums = [1, 1, 2, 1, 1]k = 3
Valid subarrays:
1. [1, 1, 2, 1]
2. [1, 2, 1, 1]
Output: 2

## Logic / Approch -

1. Create a helper function
Create subarray() to count all subarrays containing "at most k" (i.e less than or equal to ) odd numbers.

2. Initialize sliding window
- left and right represent window boundaries.
- odd_num tracks odd numbers.
- count stores valid subarrays.

3. Expand the window   - Traverse the array untill right < len(nums)
"Move right forward"->(At last) and increase odd_num whenever the current element is odd.

4. Maintain the window
If the number of odd elements exceeds k, then first check leftmost element is odd or even,if odd then dec odd_count  
move left forward until the window becomes valid again.

5. Count valid subarrays
#! count += (right - left + 1)
This counts every valid subarray ending at the current right index.

6. Return count for the subarray function

7. Calculate exactly k
#! return subarray(nums, k) - subarray(nums, k - 1)

Subtracting these two counts gives the number of subarrays containing exactly k odd numbers.
# For example, if goal = 2:
# - subarray(nums, 2) counts sums of 0, 1 and 2.
# - subarray(nums, 1) counts sums of 0 and 1.
# Subtracting removes all sums smaller than 2.

# Only subarrays with sum exactly 2 remain.
'''
