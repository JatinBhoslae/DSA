
class Solution(object):
    def sumSubarrayMins(self, arr):
        
        def nse(arr):
            stack = []
            result = [len(arr)] * len(arr)  # Default boundary is n when no next smaller-or-equal element exists

            for i in range(len(arr)):
                while stack and arr[stack[-1]] >= arr[i]:  # Pop greater or equal elements,mean current element is smaller element
                    result[stack.pop()] = i  # Current index is the next smaller-or-equal index

                stack.append(i)  # Store current index for future elements

            return result

        def pse(arr):
            stack = []
            result = []

            for i in range(len(arr)):
                while stack and arr[stack[-1]] >= arr[i]:  # Remove greater or equal elements to find strictly smaller

                    stack.pop()

                if not stack:
                    result.append(-1)  # No smaller element exists on the left
                else:
                    result.append(stack[-1])  # Stack top is the previous smaller index

                stack.append(i)  # Store current index

            return result

        total = 0                # To calculate minimum sum of every subarray
        next_smaller = nse(arr)  # Find next smaller-or-equal indices
        prev_smaller = pse(arr)  # Find previous strictly smaller indices
        mod = 10**9 + 7          #To avoide big answer use this mod

        for i in range(len(arr)):
            left = i - prev_smaller[i]  # Number of possible starting positions
            right = next_smaller[i] - i  # Number of possible ending positions

            total = (total + left * right * arr[i]) % mod  # Add current element's contribution

        return total

n = int(input())  # Read array size
arr = list(map(int, input().split()))  # Read array elements

solution = Solution()
print(solution.sumSubarrayMins(arr))  # Print final answer

'''
## What they want
You are given an integer array arr.

You need to:
1. Find all possible contiguous subarrays.
2. Find the minimum element in each subarray.
3. Add all those minimum elements.
4. Return the sum modulo (10^9+7).

Example:
Input:
arr = [3, 1, 2, 4]

All subarrays and their minimums:
Subarray	Minimum
[3]	        3
[1]	        1
[2]     	2
[4]     	4
[3,1]   	1
[1,2]	    1
[2,4]	    2
[3,1,2] 	1
[1,2,4]	    1
[3,1,2,4]	1

Total = 3+1+2+4+1+1+2+1+1+1
Output: 17

## Complete logic / approach

Step 1: Find Next Smaller Element (NSE) -   equal element also acts as a boundary
- Intialize array result with len(arr) and length is also len(arr) i.e. #! result = [len(arr)] * len(arr)
- Traverse the array from left to right.
- Maintain a stack of indices.
- Pop the stack top (index), if stack top is greater than equal to the element to the current element 
- Then current index becomes its next smaller-or-equal index.
- Store the current index in the stack.
- If no next smaller-or-equal element exists, its boundary remains n.

Step 2: Find Previous Smaller Element (PSE) -   we want a strictly smaller element on the left
- Traverse the array from left to right.
- Maintain another stack of indices.
- Pop while the stack-top value is greater than or equal to the current value.
- If the stack becomes empty, store -1.
- Otherwise, the stack top is the previous strictly smaller element.
- Push the current index in the stack

Step 3: Calculate contribution
For every index i:
- Calculate the left distance using i - prev_smaller[i].
- Calculate the right distance using next_smaller[i] - i.
- Traver arr from left to right to count minimum subarray for every element 
- Multiply both distances by arr[i].
- Add the contribution to total.
- Apply modulo.

Step 4: Return the total

For equal elements:
- PSE: Pop the equal element (>=). Ignore it because we want a strictly smaller element on the left.
- NSE: Pop the equal element (>=) from the stack and assign its index as the next boundary. So an equal element also acts as a boundary.

PSE	                        NSE
Equal element is ignored	Equal element is considered a boundary
Find strictly smaller   	Find smaller or equal
'''
