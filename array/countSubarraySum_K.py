
def subarraySum(nums, k):
    # Store prefix sum and its frequency
    mp = {0: 1}

    prefix_sum = 0
    count = 0

    # Traverse the array
    for i in range(len(nums)):

        # Calculate the current prefix sum
        prefix_sum += nums[i]

        # Check if a previous prefix sum gives sum k
        if prefix_sum - k in mp:
            count += mp[prefix_sum - k]     # here we are not doing "count += 1" cz we are inc count no. of times that  prefix_sum - k present 

        # Update the frequency of current prefix sum
        if prefix_sum in mp:
            mp[prefix_sum] += 1     # if it is already presnt then just simply add 1 
        else:
            mp[prefix_sum] = 1      # and not present then add in mp and intialize with 1 

    # Return the total number of valid subarrays
    return count


# Take array input and convert elements into integers
nums = list(map(int, input().split()))

# Take target sum input
k = int(input())

# Call function and print the result
result = subarraySum(nums, k)
print(result)

'''
Given an integer array nums and an integer k, find the total number of contiguous subarrays whose sum is equal to k.

### Logic / Approach (Prefix Sum + HashMap)

1. Initialize a HashMap mp = {0: 1} to store the frequency of prefix sums.
2. Initialize prefix_sum = 0 and count = 0.

3. Traverse the array using a for loop.
4. Add the current element to prefix_sum.

5. Calculate the required previous prefix sum using prefix_sum - k.
6. Check whether this required prefix sum exists in the HashMap.
7. If it exists, add its frequency to count because each occurrence represents a valid subarray.

8. Update the frequency of the current prefix sum in the HashMap. 
    - If it already exists, increment its frequency; otherwise, insert it with frequency 1.
    
9. Return count.

Example 1:
Input: nums = [1,1,1], k = 2
Output: 2

Example 2:
Input: nums = [1,2,3], k = 3
Output: 2

'''

## By using XOR


class Solution:
    def subarraysWithXorK(self, nums, k):
        # Store prefix XOR and its frequency
        mp = {0: 1}

        prefix_xor = 0
        count = 0

        # Traverse the array
        for i in range(len(nums)):

            # Calculate current prefix XOR
            prefix_xor ^= nums[i]

            # Check if required prefix XOR exists
            if prefix_xor ^ k in mp:
                count += mp[prefix_xor ^ k]

            # Update frequency of current prefix XOR
            if prefix_xor in mp:
                mp[prefix_xor] += 1
            else:
                mp[prefix_xor] = 1

        return count
