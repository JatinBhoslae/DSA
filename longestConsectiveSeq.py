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
        
# 
# First we find the first number in the consective sequence using i - i  not in num_set
# And then store that value in current and set count = 1
# And after that just check current + 1 is in the num_set if yes then inc count and current by 1 
# At last check count value is greater than max_count if yes then assign count value to the max_count 