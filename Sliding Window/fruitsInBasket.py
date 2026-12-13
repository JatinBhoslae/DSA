
class Solution(object):
    def totalFruit(self, fruits):
        basket = {}       # Stores fruit types and their frequencies
        left = 0          # Starting index of the sliding window
        max_fruits = 0     # Stores the maximum number of fruits collected

        # Traverse the array using i as the right pointer
        for i in range(len(fruits)):

            # If fruit already exists, increase its frequency
            if fruits[i] in basket:
                basket[fruits[i]] += 1
            # Otherwise, add this new fruit type with frequency 1
            else:
                basket[fruits[i]] = 1
            # basket[fruits[i]] = basket.get(fruits[i], 0) + 1

            # We can carry at most 2 different fruit types
            # If dictionary has more than 2 keys, shrink the window
            while len(basket) > 2:

                # Remove one occurrence of the leftmost fruit
                basket[fruits[left]] -= 1

                # If its frequency becomes zero, no such fruit
                # remains in the current window, so remove its key
                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]

                # Move the starting pointer forward
                left += 1
            
            right = i + 1               # inc window size
            # Calculate current valid window length
            # Update maximum fruits collected if current window is larger
            max_fruits = max(max_fruits, right - left)

        # Return the maximum number of fruits collected
        return max_fruits


# Input
fruits = list(map(int, input().split()))

# Execute
obj = Solution()
print(obj.totalFruit(fruits))


'''
You are given an array where each number represents a fruit type.

You have exactly 2 baskets, and each basket can hold only one type of fruit.

Your task is to find the maximum number of fruits you can collect from a continuous section of the array.
- You can collect only one fruit from each tree.
- You cannot skip trees.
- You can have at most 2 different fruit types.

Example 1:
Input: fruits = [1,2,1]
Output: 3
Explanation: We can pick from all 3 trees.

Example 2:
Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can pick from trees [1,2,2].
If we had started at the first tree, we would only pick from trees [0,1].

Example 3:
Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can pick from trees [2,3,2,2].
If we had started at the first tree, we would only pick from trees [1,2].

## Logic / Approach

1. Initialize a dictionary: Store each fruit type and its frequency inside the current sliding window.
    - initialize left to track window starting and max_fruits track no of fruits collected

2. Traverse the array: Use i (as the right pointer to expand the window).

3. Update frequency: If the fruit already exists in the dictionary, increase its frequency. Otherwise, insert it with frequency 1.

4. Check the basket limit: If the dictionary contains more than 2 keys, it means the current window has more than 2 distinct fruit types.
5. Shrink the window:
    ** Continue until only 2 distinct fruit types remain. **
    - Decrease the frequency of the fruit at left.
    - If its frequency becomes zero, delete that fruit type from the dictionary.
    - Move left forward.
    
6. Calculate window length: Once the window becomes valid, calculate its length.
    #! right = i + 1

7. Update maximum: Compare the current window length as (right - left) with max_trees and keep the larger value.

8. Return the answer: After traversing the complete array, return max_trees.
'''
