class Solution:
    def longestSubarray(self, nums, k):
        prefix_sum = 0
        max_len = 0
        mp = {}
        start = -1
        end = -1

        for i in range(len(nums)):
            prefix_sum += nums[i]

            if prefix_sum == k:
                max_len = i + 1
                start = 0
                end = i
            
            if prefix_sum not in mp:
                mp[prefix_sum] = i

            if (prefix_sum-k) in mp:
                length = i - mp[prefix_sum-k]
                if length > max_len:
                    max_len = length
                    start = mp[prefix_sum - k] + 1
                    end = i
        return max_len, nums[start:end+1]

s = Solution()
print(s.longestSubarray([2,4,3,5,6,4,1],10))

# # code with no subarray only subarray count
class Solution:
    def longestSubarray(self, nums, k):
        max_length = 0
        prefix_sum = 0

        # Store prefix sum and its first occurrence index
        # 0:-1 handles subarrays starting from index 0
        mp = {0: -1}

        for i in range(len(nums)):

            # Calculate running prefix sum
            prefix_sum += nums[i]

            # Check whether an earlier prefix sum exists
            # whose difference with current prefix sum is k
            if prefix_sum - k in mp:

                # Calculate the length of the subarray
                length = i - mp[prefix_sum - k]

                # Update maximum length
                if length > max_length:
                    max_length = length

            # Store only the first occurrence of prefix sum
            if prefix_sum not in mp:
                mp[prefix_sum] = i

        return max_length

nums = list(map(int, input().split()))      # for taking array as input 
k = int(input())                            # take input k i.e. sum

result = longestSubarray(nums, k)
print(result)


# Gives array nums of size n and interger k , We have to find the length of the longest sub-array that sums equals to k and if no such sub-array then return 0
'''
Given an array of integers nums and an integer k, find the length of the longest contiguous subarray whose sum is exactly equal to k.

Example:
nums = [1, 2, 1, 1, 1]k = 3Output = 3
The longest subarray is [1, 1, 1], whose sum is 3 and length is 3.

## Logic / Approach - We use Prefix Sum + Hashmap to solve this problem in O(n) average time.

1. Initialize prefix_sum = 0 to maintain the running sum of elements.
2. Initialize max_length = 0 to store the maximum subarray length.
3. Initialize mp = {0: -1} to handle subarrays that start from index 0.

4. Traverse the array using a loop.
5. Add the current element to prefix_sum.

6. Calculate prefix_sum - k. This tells us which previous prefix sum we need to get a subarray sum equal to k.
7. Check whether this required prefix sum exists in the hashmap.
8. If it exists, calculate the subarray length using current index - previous prefix sum index.

9. Update max_length if the calculated length is greater.
10. If the current prefix sum is not already in the hashmap, store it with its index. We keep the first occurrence to get the longest possible subarray.
11. Finally, return max_length.

# # prefix_sum - k helps find the beginning of a valid subarray.
# # mp = {0: -1} handles subarrays starting from index 0.

Example 1
Input: nums = [10, 5, 2, 7, 1, 9],  k=15
Output: 4
Explanation:
The longest sub-array with a sum equal to 15 is [5, 2, 7, 1], which has a length of 4. 
This sub-array starts at index 1 and ends at index 4, and the sum of its elements (5 + 2 + 7 + 1) equals 15. 
Therefore, the length of this sub-array is 4.

Example 2
Input: nums = [-3, 2, 1], k=6
Output: 0
Explanation:
There is no sub-array in the array that sums to 6. 
Therefore, the output is 0.
'''


## Thia works only for positive numbers including zeros main advantage it take O(n) time complexity but space only O1)
class Solution:
    def longestSubarray(self, nums, k):
        prefix_sum = 0
        start = 0
        max_length = 0

        for i in range (len(nums)):
            prefix_sum += nums[i]

            while prefix_sum > k :
                prefix_sum -= nums[start]
                start += 1

            if prefix_sum == k:
                length = i - start + 1

                if length > max_length :
                    max_length = length

        return max_length

'''
Logic / Approach (Statement Form)
1. Initialize prefix_sum = 0, start = 0 and max_length = 0.

2. Traverse the array using a for loop.
3. Add the current element to prefix_sum.

4. If prefix_sum > k, shrink the window using a while loop by subtracting elements from the left and incrementing start.

5. If prefix_sum == k, calculate the current window length using i - start + 1.

6. Update max_length if the current window length is greater.
7. Return max_length.


# while is used to shrink the window until the sum becomes less than or equal to k.
# Sliding Window works with non-negative numbers, including zeros.
# Time Complexity: O(n).
# Auxiliary Space: O(1).

'''
