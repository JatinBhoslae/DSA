class Solution(object):
    def dailyTemperatures(self, temperatures):
        n = len(temperatures)                  # Store the total number of days.
        stack = []                             # Store indices of days waiting for a warmer temperature.
        result = [0] * n                       # Initially, assume no warmer day exists for every day.

        for i in range(n):                     # Traverse temperatures from left to right.

            while stack and temperatures[stack[-1]] < temperatures[i]:  # Check whether current temperature is warmer than the previous unresolved day.
            # And also check is stack empty or not 

                prev = stack.pop()             # Remove the previous day's index because its warmer day is now found.
                result[prev] = i - prev        # Calculate waiting days using current index minus previous index.

            stack.append(i)                    # Store current index because its next warmer day is not found yet.

        return result                          # Return the waiting days for every day.

# Read the number of days.
n = int(input())

# Read all daily temperatures.
temperatures = list(map(int, input().split()))

# Create the Solution object.
solution = Solution()

# Get the answer.
result = solution.dailyTemperatures(temperatures)

# Print the result without list brackets.
print(*result)

'''
You are given an array containing daily temperatures.
For every day, you need to find how many days you must wait until a warmer temperature occurs.
If no warmer temperature exists in the future, return 0.

Example 1:
Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]

Example 2:
Input: temperatures = [30,40,50,60]
Output: [1,1,1,0]

Example 3:
Input: temperatures = [30,60,90]
Output: [1,1,0]

## Logic / Approach

1. First, calculate the length of the temperature array and create an empty stack.
    - Create a result array of size n, initialized with zeros. These zeros represent days for which no warmer temperature has been found.
    
2. Traverse the temperature array from left to right using index i.

3. For every current temperature, check whether the stack is empty. If it is not empty, compare the current temperature with the temperature at the index stored on top of the stack.
4. If the current temperature is greater, it means we have found the next warmer day for the previous unresolved day.
5. Remove that previous index from the stack using pop() and store it in prev.
    #! prev = stack.pop() 

6. Calculate the waiting days by subtracting the previous index from the current index (i - prev) and store the answer at result[prev].
    #! result[prev] = i - prev

7. Continue the while loop because the current temperature might also be warmer than multiple previous unresolved temperatures.

8. Once all previous temperatures that are smaller than the current temperature have been resolved, 
push the current index into the stack.

9. Finally, return the result array. 
'''
