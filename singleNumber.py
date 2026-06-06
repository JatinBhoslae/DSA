class Solution(object):
    def singleNumber(self, nums):
        result = 0
        for i in nums:
            result ^= i
        return result

s = Solution()
print(s.singleNumber(nums = [4, 1, 2, 1, 2]))

# Here all the numbers are exactly occurs twice and only one number is occur once
# Start with result = 0
# Go through with loop 
# and use XOR operator result = result ^ i  where, i is numbers in the array 