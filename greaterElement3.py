
class Solution(object):
    def nextGreaterElement(self, n):
        nums = list(str(n))
        length = len(nums)
        i = length - 2

        while i >= 0 and nums[i] >= nums[i + 1]:    # Find the first digit from the right that is smaller than its next digit
            i -= 1

        if i < 0:   # No greater permutation exists
            return -1

        j = length - 1

        while nums[i] >= nums[j]:   # Find the smallest digit from the right that is greater than the pivot
            j -= 1

        nums[i], nums[j] = nums[j], nums[i]     # Swap the pivot with that digit

        # Reverse the suffix to make it as small as possible
        left = i + 1
        right = length - 1

        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

        result = int("".join(nums))

        # Check 32-bit signed integer limit
        if result > 2**31 - 1:
            return -1

        return result

'''
The question gives you an integer n. You need to rearrange its digits to find the smallest possible number that is greater than the original number.

Conditions:
- Use exactly the same digits.
- The new number must be greater than n.
- Find the smallest possible greater number.
- If no greater number exists, return -1.
- The answer must fit within a 32-bit signed integer.

Example:
Input: 1243
Output: 1324

Explanation:
- Original number: 1243
- Rearrange the digits to get a greater number.
- 1324 is the smallest number greater than 1243 using the same digits.

2. Logic / Approach

1. Convert the given integer into a list of digits so that we can swap elements easily.

2. Start traversing from the second-last digit towards the beginning to find the first digit that is smaller than the digit immediately after it. This digit is called the pivot.

3. If no pivot is found, it means the digits are already arranged in descending order. No greater permutation is possible, so return -1.

4. Traverse from the right side to find the first digit greater than the pivot. This gives us the smallest possible digit that can replace the pivot.
5. Swap the pivot with that digit to make the number greater.

6. Reverse all digits after the pivot because we need the remaining digits in ascending order to obtain the smallest possible greater number.

7. Join the digits and convert them back into an integer.

8. Check whether the resulting number exceeds the 32-bit signed integer limit (2³¹ - 1). If it does, return -1.

9. Otherwise, return the resulting number.

'''
