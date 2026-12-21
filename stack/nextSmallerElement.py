
# Function to find Next Smaller Element
def nextSmallerElements(arr):
    n = len(arr)
    stack = []              # Store indices of elements whose next smaller element is not found
    result = [-1] * n       # Initially, assume no smaller element exists on the right

    for i in range(n):      # Traverse the array from left to right

        # Resolve previous elements whenever the current element is smaller
        while stack and arr[stack[-1]] > arr[i]:

            # pop the stack top, Store the current element as its next smaller element
            result[stack.pop()] = arr[i]

        # Push current index because its next smaller element is not found yet
        stack.append(i)

    # Return the next smaller elements
    return result


# Take array size as input
n = int(input())

# Take array elements as input
arr = list(map(int, input().split()))

# Find and print next smaller elements
print(*nextSmallerElements(arr))

'''
Given an array, find the Next Smaller Element (NSE) for every element.
- For each element, find the first smaller element on its right.
- If no smaller element exists on the right, return -1.
- The element itself cannot be considered.

Example:
arr = [4, 8, 5, 2, 25]
Expected output:
[2, 5, 2, -1, -1]

Explanation:
- 4 → Next smaller element is 2.
- 8 → Next smaller element is 5.
- 5 → Next smaller element is 2.
- 2 → No smaller element on the right, so -1.
- 25 → No smaller element on the right, so -1.

## Logic / Approach

1. Create a stack to store the indices of elements whose next smaller element has not been found yet.
    - Create a result array of size n, initially filled with -1, because some elements might not have a smaller element on their right.
    
2. Traverse the array from left to right using a loop.

3. For every current element, check whether the stack is empty or not.
    - If the stack is not empty, compare the current element with the element at the index stored at the top of the stack.
    - If the current element is smaller, it becomes the Next Smaller Element for the index stored at the top of the stack.

7. Pop that stack top, from the stack and update its corresponding position in the result array.
8. Continue popping while the current element is smaller than the elements represented by the indices at the top of the stack.

9. Once the condition becomes false or the stack becomes empty, push the current index into the stack because its next smaller element has not been found yet.

10. After traversing the complete array, return the result. 
    - Any indices remaining in the stack will retain -1 in the result array.
'''
