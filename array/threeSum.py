class Solution(object):
    def threeSum(self, nums):
        n = len(nums)
        nums.sort()  # Sort to use two pointers and skip duplicates
        result = []

        for i in range(n):

            # Skip duplicate starting numbers
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # No valid triplet possible if starting number is positive
            if nums[i] > 0:
                break

            left = i + 1
            right = n - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1   # Move both pointers after finding a triplet
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1

                elif total < 0:
                    left += 1   # Need a larger sum

                else:
                    right -= 1  # Need a smaller sum

        return result


'''
Given an integer array nums, find all unique triplets [a, b, c] such that:
1. a + b + c = 0.
2. All three numbers must be at different indices.
3. The answer must not contain duplicate triplets.
4. Return all valid triplets.
Example:
Input: nums = [-1, 0, 1, 2, -1, -4]
Output: [[-1, -1, 2], [-1, 0, 1]]

## Logic  
1. Sort the array so that we can use the Two Pointer approach and easily identify duplicates.
2. Initialize an empty list result to store all valid triplets.
3. Use a for loop to select the first number of each triplet using index i.
4. Check whether the current number is equal to the previous number. If yes, use continue to skip it because we have already processed that starting number.
5. If the current starting number is greater than zero, use break because all remaining numbers will also be positive, so a sum of zero is impossible.
6. Initialize two pointers:
    - left = i + 1 to select the second number.
    - right = n - 1 to select the third number.
7. Run a while loop as long as left < right and calculate the sum of all three numbers.
8. If the sum is zero, add the triplet to result and move both pointers inward to search for other possible triplets.
9. After finding a triplet, skip duplicate values from both pointers to avoid storing the same triplet again.
    - use while loop and check left < right and nums[left] == nums[left - 1]
    - and one more while loop for right to check again left < right and nums[right] == nums[right + 1]
10. If the sum is less than zero, increment left because we need a larger sum.
11. If the sum is greater than zero, decrement right because we need a smaller sum.
12. Continue until the pointers meet or cross, then move to the next starting number.
13. Finally, return result containing all unique triplets.
'''
