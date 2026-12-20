
class Solution(object):
    def asteroidCollision(self, asteroids):
        stack = []  # Stores asteroids that are still alive after collisions
        i = 0       # Tracks the current asteroid being processed

        while i < len(asteroids):  # Process every asteroid from left to right

            # Collision happens only when the previous asteroid moves right (+) and the current asteroid moves left (-)
            while stack and stack[-1] > 0 and asteroids[i] < 0:

                if abs(asteroids[i]) > abs(stack[-1]):  # Current asteroid is bigger, so destroy the stack's top asteroid
                    stack.pop()  # Remove the destroyed asteroid; current asteroid may collide again

                elif abs(asteroids[i]) == abs(stack[-1]):   # Both asteroids have equal size, so both get destroyed
                    stack.pop()     # Remove the previous asteroid
                    i += 1          # Move to the next asteroid because the current one is also destroyed
                    break           # Stop checking collisions for the destroyed current asteroid

                else:               # Stack's top asteroid is bigger, so current asteroid gets destroyed
                    i += 1  # Move to the next asteroid because current asteroid cannot survive
                    break  # Stop checking because the current asteroid is destroyed

            else:
                # Executes when no collision is possible or all previous asteroids are destroyed
                # Also executes if the inner while condition becomes False naturally
                stack.append(asteroids[i])  # Current asteroid survives, so add it to the stack
                i += 1                      # Move to the next asteroid

        return stack  # Return all asteroids that survived

# Read the number of asteroids
n = int(input())

# Read the asteroid values
asteroids = list(map(int, input().split()))

# Create Solution object
solution = Solution()

# Calculate surviving asteroids
result = solution.asteroidCollision(asteroids)

# Print surviving asteroids
print(*result)

'''
## What they want
The question gives you an array of integers representing asteroids.
- Positive number means the asteroid moves towards the right.
- Negative number means the asteroid moves towards the left.
- Absolute value represents the asteroid's size.
- When two asteroids collide, the smaller one gets destroyed.
- If both have equal sizes, both get destroyed.
- Asteroids moving in the same direction never collide.
- Return the remaining asteroids in their original relative order.

Example:
Input: [5, 10, -5]
- 5 and 10 move right.
- -5 moves left.
- 10 and -5 collide.
- 10 survives because its size is greater.
- 5 also survives.
Output: [5, 10]

##. Logic / Approach

1. Create an empty stack to store asteroids that survive collisions.
2. Start traversing the asteroid array using index i.

3. Check whether the stack is non-empty, its top asteroid is positive, and the current asteroid is negative. Only in this situation can a collision happen.

4. If the current asteroid's absolute size is greater than the stack's top asteroid, remove the stack's top asteroid because it gets destroyed.
5. Continue checking the same current asteroid against the new stack top because it may collide with another asteroid.

6. If both asteroids have equal sizes, remove the stack's top asteroid and destroy the current asteroid as well. Increment i and use break because the current asteroid no longer exists.

7. If the stack's top asteroid is bigger, the current asteroid gets destroyed. Increment i and use break because it cannot collide further.

8. The inner while-else executes when the collision loop finishes naturally without break. This means the current asteroid has survived or no collision was possible.
9. Append the surviving current asteroid to the stack and increment i.

10. Repeat until all asteroids have been processed.
11. Return the stack containing all surviving asteroids.
'''

