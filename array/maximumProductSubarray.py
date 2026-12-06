class Solution(object):
    def maxProduct(self, nums):
        max_product = nums[0]
        min_product = nums[0]
        result = nums[0]

        for i in range(1, len(nums)):

            # If negative, swap maximum and minimum
            if nums[i] < 0:
                max_product, min_product = min_product, max_product

            # Find maximum product ending at current index
            max_product = max(nums[i], nums[i] * max_product)

            # Find minimum product ending at current index
            min_product = min(nums[i], nums[i] * min_product)

            # Update overall maximum product
            result = max(result, max_product)
            # if max_product > result:
            #     result = max_product

        return result

'''
Given an integer array nums, find the maximum product of a contiguous, non-empty subarray and return that product.
- The subarray must contain consecutive elements.
- It can contain positive numbers, negative numbers, and zeros.
- We need to return the maximum possible product.


## Logic Dynamic Programming
1. Initialize three variables with the first element:
- max_product: Stores the maximum product ending at the current index.
- min_product: Stores the minimum product ending at the current index.
- result: Stores the overall maximum product found so far.

2. Traverse the array from the second element.

3. If the current element is negative, swap max_product and min_product because multiplying by a negative number can turn the minimum product into the maximum product.

4. Update max_product by choosing the maximum between:
- The current element alone (start a new subarray).
- The current element multiplied by the previous maximum product (extend the subarray).

5. Update min_product by choosing the minimum between:
- The current element alone.
- The current element multiplied by the previous minimum product.

6. Update result with the maximum of result and max_product.

7. Return result after traversing the entire array.
'''
