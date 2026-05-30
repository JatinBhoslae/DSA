class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        max_count = 0
        for i in nums:
            if i == 1:
                count+=1
                if count > max_count:
                    max_count = count
            else:
                count = 0   
        return max_count
'''
First initialize count and max_count with zero
and then check in array where is it one if one find then enter into if condition and inc count by one
now check if the max_count is bigger than count or not if yes then update the max_count value to the count 
and at last in else set count is zero
cz when one is not found that mean sequence of one is disturbed and find new bigger sequence than existing if present 
'''
