
class Solution(object):
    def nextGreaterElement(self, nums1, nums2):

        dict1 = {}      # Stores the Next Greater Element of each number from nums2.
        stack = []      # Maintains elements whose Next Greater Element has not been found yet.
        result = []      # Stores the final answers for nums1 in the same order.

        # STEP 1: Find the Next Greater Element for every element in nums2.
        for i in nums2:

            # If the stack is not empty and current element is greater than the stack's top,
            # then the current element is the Next Greater Element
            while stack and stack[-1] < i:

                dict1[stack[-1]] = i     # stack's top element -> current greater element.
                stack.pop()              #  Remove the element because its Next Greater Element has now been successfully found.

            stack.append(i)              # Push the current element because its own Next Greater Element may appear later.

        # STEP 2: Find answers for nums1 using the dictionary.
        for i in nums1:

            # If the element exists in the dictionary, its Next Greater Element has been found.
            if i in dict1:
                result.append(dict1[i])

            else:                       # If it does not exist, no greater element was found.
                result.append(-1)

        return result                    # Return answers in the original order of nums1.


# TCS NQT-style input
n = int(input())
nums1 = list(map(int, input().split()))

m = int(input())
nums2 = list(map(int, input().split()))

solution = Solution()
result = solution.nextGreaterElement(nums1, nums2)

print(*result)


'''
You are given two arrays:
- nums1: Contains elements whose Next Greater Element you need to find.
- nums2: Contains the larger array where you search for those elements.
For every element in nums1, find the first element greater than it that appears on its right side in nums2.

If no greater element exists on its right side, return -1.

Example:
nums1 = [4, 1, 2]   nums2 = [1, 3, 4, 2]

Explanation:
Take one by one element from nums1
- For 4: No element exists to its right in nums2, so answer is -1.
- For 1: The first greater element on its right is 3.
- For 2: No element exists to its right, so answer is -1.
Output:
[-1, 3, -1]

## Logic / Approach (Statement Form)
1. Create an empty dictionary to store the relationship between each element and its Next Greater Element.
    - Create an empty stack to maintain elements whose Next Greater Element has not been found.
    - Create an empty result list to store the final answers.
    
2. Traverse nums2 from left to right.
3. For every current element, check whether the stack is empty.
    - If the stack is not empty, compare the current element with the top element of the stack.
    - If the current element is greater than the stack's top, it becomes the Next Greater Element of that stack element.
    
4. Store this in the dictionary, where the stack's top is the key and the current element is its value.
5. Remove the stack's top because its Next Greater Element has been found.
6. Repeat this comparison until the stack becomes empty or its top is greater than or equal to the current element.

7. Push the current element into the stack because its Next Greater Element may appear later.

8. After processing all elements of nums2, traverse nums1.

9. Check whether each element exists as a key in the dictionary.
10. If it exists, append its corresponding Next Greater Element to the result list.
11. If it does not exist, append -1.

12. Return the result list.
'''


class Solution(object):
    def nextGreaterElement(self, nums1, nums2):

        result = []

        for i in range(len(nums1)):

            for j in range(len(nums2)):

                if nums1[i] == nums2[j]:

                    j += 1

                    while j < len(nums2) and nums2[j] <= nums1[i]:
                        j += 1

                    if j == len(nums2):
                        result.append(-1)
                    else:
                        result.append(nums2[j])

                    break

        return result