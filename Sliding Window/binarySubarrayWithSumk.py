class Solution(object):
    def numSubarraysWithSum(self, nums, goal):

        # Helper function to count subarrays having sum <= goal.
        def subarray(nums, goal):

            # A binary array contains only 0 and 1,
            # so a negative sum is impossible.
            if goal < 0:
                return 0

            left = 0
            right = 0
            count = 0
            sum1 = 0

            # Move right through the array to expand the window.
            while right < len(nums):

                # Include the current element in the window sum.
                sum1 += nums[right]

                # If the sum exceeds the allowed goal,
                # remove elements from the left until it becomes valid.
                while sum1 > goal:
                    sum1 -= nums[left]
                    left += 1

                # Every subarray ending at right and starting
                # from left to right has a sum <= goal.
                # So, add all these possible subarrays.
                count += (right - left + 1)

                # Move right to process the next element.
                right += 1

            # Return the total number of subarrays with sum <= goal.
            return count

        # Subtract subarrays with sum <= goal-1 from those with sum <= goal.
        # The remaining subarrays have sum exactly equal to goal.
        return subarray(nums, goal) - subarray(nums, goal - 1)


# Input
nums = list(map(int, input("Enter array elements: ").split()))
goal = int(input("Enter goal: "))

# Create an object and call the method.
obj = Solution()
result = obj.numSubarraysWithSum(nums, goal)

# Display the total number of subarrays with sum exactly equal to goal.
print("Number of subarrays:", result)


'''
Count the number of continuous subarrays whose sum is exactly equal to goal.

Example 1:

Input: nums = [1,0,1,0,1], goal = 2
Output: 4
Explanation: The 4 subarrays are bolded and underlined below:
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]
Example 2:

Input: nums = [0,0,0,0,0], goal = 0
Output: 15

## Logic / Approach

1. Create a helper function to count subarrays having sum at most goal.
    - first check goal is neagtive if yes then return 0

2. Initialize two pointers, left and right, to maintain a sliding window.
    - and initialize "sum" to calclulate sum of nums and "count" to count valid subarray
    
3 . Run While loop till --> #! right < len(nums)
4. Expand the window by adding the element at right to sum1.

4. If the sum exceeds goal, 
    - subtract nums[left] from the sum and then shirk the window by inc left until the condition is satisfied

5. After shrinking, all subarrays ending at right and starting from left to right are valid.
6. Add their count using right - left + 1.

7. Move right forward and repeat.

8. Finally, subtract the count of subarrays with sum at most goal - 1 from the count with sum at most goal.
'''

# This is the main mathematical trick.

# For example, if goal = 2:
# - subarray(nums, 2) counts sums of 0, 1 and 2.
# - subarray(nums, 1) counts sums of 0 and 1.
# Subtracting removes all sums smaller than 2.

# Only subarrays with sum exactly 2 remain.

class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        prefix_sum = 0
        count = 0
        # An empty prefix has sum 0 and occurs once.
        mp = {0: 1}

        for i in range(len(nums)):

            # Calculate the prefix sum up to the current index.
            prefix_sum += nums[i]

            # Find how many previous prefix sums can form
            # a subarray whose sum equals goal.
            if prefix_sum - goal in mp:
                count += mp[prefix_sum - goal]

            # Store the frequency of the current prefix sum.
            if prefix_sum in mp :
                mp[prefix_sum] += 1
            else:
                mp[prefix_sum] = 1
            # mp[prefix_sum] = mp.get(prefix_sum, 0) + 1

        return count


'''
Parameter	                            Sliding Window	Prefix Sum + HashMap
Time	                                O(n)	        O(n)
Auxiliary Space	                        O(1)	        O(n)
Extra data structure	                None	        Dictionary
Works with negative numbers?	        No	            Yes
Requires binary/non-negative array?	    Yes	            No

'''

class Solution(object):
    def numberOfSubarrays(self, nums, k):

        # Stores the frequency of each prefix odd count.
        # Initially, zero odd numbers have occurred once.
        freq = {0: 1}

        odd_count = 0
        count = 0

        for num in nums:

            # If the current number is odd, increase the prefix count.
            if num % 2 == 1:
                odd_count += 1

            # We need a previous prefix with (odd_count - k) odd numbers.
            # The difference between current and previous prefix
            # gives exactly k odd numbers in the subarray.
            count += freq.get(odd_count - k, 0)

            # Store the frequency of the current prefix odd count.
            freq[odd_count] = freq.get(odd_count, 0) + 1

        return count


# Input
nums = list(map(int, input().split()))
k = int(input())

obj = Solution()
print(obj.numberOfSubarrays(nums, k))