
class Solution(object):
    def longestOnes(self, nums, k):
        max_count = 0       # To count max consective ones
        temp = k            # to track k i.e. how many zero we can flip
        left = 0            # To track starting point of window

        for i in range(len(nums)):

            # Decrease available flips when encountering zero   --> use k first
            if nums[i] == 0:
                temp -= 1

                # Shrink window if available flips become negative
                while temp < 0:
                    if nums[left] == 0:
                        temp += 1   # Inc temp i.e bit that can allow to flip -> when starting 0 bit removed
                    left += 1       # Shrink window

            # Calculate current window length
            right = i + 1

            # Update maximum window length
            max_count = max(max_count, right - left)

        return max_count


# Input
nums = list(map(int, input().split()))
k = int(input())

# Execute
obj = Solution()
print(obj.longestOnes(nums, k))


'''
Given an array containing only 0 and 1, and an integer k:
- You can flip at most k zeros into ones.
- Find the maximum length of a continuous subarray containing only ones after flipping.

Example 1:
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.

Example 2:
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.

## Logic / Approach

1. Initialize temp = k to track the remaining number of zeros you can flip and max_count to count no. of consective ones
2. Initialize left = 0 to mark the starting position of the sliding window.

3. Traverse the array using i (right pointer) till nums.
4. Whenever you encounter 0, decrease temp because one flip is consumed.
5. If temp becomes negative, your window contains more than k zeros.
    - Move left forward to shrink the window.
    - If the element leaving the window is 0, restore one available flip , (do +1 temp).
    
6. Once the window becomes valid, calculate its length using:
    #! right - left
    
7. Update max_count whenever you find a larger valid window.

8. Return max_count.
'''
