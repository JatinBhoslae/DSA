
class Solution(object):
    def nextGreaterElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        n = len(nums)

        # Initially, assume no greater element exists for any index.
        result = [-1] * n   # If we find a Next Greater Element, we will update its position.

        stack = []          # Store indices of elements whose Next Greater Element has not been found yet.

        # Traverse the array twice (almost two complete rounds).
        # This allows to find greater elements of ending element which is present behind that number using circular list.
        for i in range(n * 2 - 1):

            i = i % n       # Convert the traversal index into a circular array index.

            # If the current element is greater than the element at the index stored on top of the stack,
            # the current element is its Next Greater Element.
            while stack and nums[stack[-1]] < nums[i]:

                # Remove the index whose answer has been found
                # and store the current element at that result position.
                result[stack.pop()] = nums[i]

            # Push each original array index only once. During the second traversal, only resolve pending indices.
            if i < n:
                stack.append(i)

        # Any index still unresolved keeps its initial value of -1.
        return result

n = int(input())
nums = list(map(int, input().split()))

solution = Solution()
result = solution.nextGreaterElements(nums)

print(*result)      #- print(result) → prints the list.
                    # - print(*result) → prints elements separated by spaces.

'''
You are given a array treat as circular.
For every element, find the first greater element on its right side.
The important difference from a normal array is that when you reach the last element, you can continue searching from the beginning.
If no greater element exists anywhere else in the circular traversal, return -1.

Example:
nums = [1, 2, 1]

Let's understand each element:
- Element 1 at index 0: Its next greater element is 2.
- Element 2 at index 1: No greater element exists, so -1.
- Element 1 at index 2: We reach the end, wrap around, and find 2.
Output:
[2, -1, 2]
So, only for greatest number -1 will comes otherwise for every we get first greater number on its right side

##Logic / Approach (Statement Form)

1. Find the length of the given array. as n = len(nums)
    - Initialize a result array of the same length with -1.
    - Create an empty stack to store indices of elements whose Next Greater Element has not been found.
    
2. Traverse the array twice, minus one iteration, to simulate circular traversal.
    #! for i in range(n * 2 - 1):
    
3. Use the modulo operator to bring the index back to the beginning after reaching the end.
    #! i = i % n
    
4. Check whether the stack is empty.
5. If it is not empty, compare the current element with the value at the index stored on top of the stack.
    #! while stack and nums[stack[-1]] < nums[i]:
    
6. If the current element is greater, it becomes the Next Greater Element of that stored index.
7. Pop that index and update its corresponding position with curret element.
    #! result[stack.pop()] = nums[i]
8. Repeat until the stack becomes empty or its top element is greater than or equal to the current element.

9. During the first traversal only, push the current index into the stack.
10. During the second traversal, only resolve pending indices without pushing them again.
    #! if i < n:
    #!     stack.append(i)
11. Any indices remaining in the stack have no greater element, so their answers remain -1.
12. Return the result array.
'''
