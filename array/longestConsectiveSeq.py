class Solution(object):
    def longestConsecutive(self, nums):
        count = 1
        max_count = 0
        num_set = set(nums)
        
        if not nums:
            return 0

        for i in num_set:
            
            if i - 1 not in num_set:
                current = i
                count = 1

                while current + 1 in num_set:
                    count += 1
                    current += 1

                if count > max_count:
                    max_count = count

        return max_count

s = Solution()
print(s.longestConsecutive(nums = [100, 4, 200, 1, 3, 2]))

# Given an array nums of n integers.
# Return the length of the longest sequence of consecutive integers. The integers in this sequence can appear in any order.

'''
Given an unsorted array of integers, find the length of the longest consecutive sequence.
- The numbers must be consecutive.
- Their original order in the array does not matter.
- Duplicate numbers should be counted only once.
- The solution should run in O(n) average time.
Example:
Input:  [100, 4, 200, 1, 3, 2]Output: 4
Explanation: The longest consecutive sequence is [1, 2, 3, 4], and its length is 4.


## Logic / Approach
1. Convert the given array into a set to remove duplicates and allow fast lookups.
2. Traverse each number in the set.
3. Check whether i - 1 exists in the set.
4. If it exists, skip the number because it is ""not the start of a sequence.""
5. If it does not exist, consider ""i as the starting number"" and initialize count = 1.
6. Use a while loop to check whether the next consecutive number (current + 1) exists.
7. If it exists, increment count and current.
8. After counting the complete sequence, update max_count if the current count is greater.
9. Return max_count.

Example 1
Input: nums = [100, 4, 200, 1, 3, 2]
Output: 4
Explanation:
The longest sequence of consecutive elements in the array is [1, 2, 3, 4], which has a length of 4. 
This sequence can be formed regardless of the initial order of the elements in the array.
Example 2
Input: nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
Output: 9
Explanation:
The longest sequence of consecutive elements in the array is [0, 1, 2, 3, 4, 5, 6, 7, 8], which has a length of 9. 
'''

# First we find the first number in the consective sequence using i - i  not in num_set
# And then store that value in current and set count = 1
# And after that just check current + 1 is in the num_set if yes then inc count and current by 1 
# At last check count value is greater than max_count if yes then assign count value to the max_count 