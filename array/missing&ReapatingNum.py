class Solution:
    def findMissingRepeatingNumbers(self, nums):
        n = len(nums)

        # Calculate the difference between actual and expected sum
        diff = sum(nums) - n * (n + 1) // 2

        # Calculate the actual sum of squares
        sq_sum = 0
        for x in nums:
            sq_sum += x * x

        # Calculate the difference between actual and expected square sum
        sq_diff = sq_sum - n * (n + 1) * (2 * n + 1) // 6

        # Find the repeating number
        A = (diff + sq_diff // diff) // 2

        # Find the missing number
        B = A - diff

        return [A, B]


'''
Given an array of size n containing numbers from 1 to n:
- One number appears twice (repeating number).
- One number is missing.
- Find both numbers and return them in the order [Repeating, Missing].
Example:
nums = [3, 5, 4, 1, 1]

Output:
[1, 2]
- Repeating number = 1
- Missing number = 2

## Logic / Approach
1. Calculate the actual sum of the array using sum(nums).
2. Calculate the expected sum of numbers from 1 to n using the formula (n(n+1)/2).
3. Subtract the expected sum from the actual sum to get diff. This gives the difference between the repeating and missing numbers: diff = (A-B).
4. Calculate the actual sum of squares by iterating through the array and adding the square of each element.
5. Calculate the expected sum of squares using the formula:
    {n(n+1)(2n+1)}/{6}
6. Subtract the expected square sum from the actual square sum to get sq_diff. This gives sq_diff = (A^2-B^2).
7. Divide sq_diff by diff to obtain (A+B), using the identity:
    A^2-B^2=(A-B)(A+B)

8. Calculate the repeating number using:
    A={diff+(sq_diff/diff)} / {2}
9. Calculate the missing number using:
    B=A-diff
10. Return [A, B].
'''
