class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        maj_ele_1 = None
        maj_ele_2 = None
        count_1 = 0
        count_2 = 0
        n = len(nums)
        for i in nums:
            if maj_ele_1 == i:
                count_1 += 1
            elif maj_ele_2 == i:
                count_2 += 1
            elif count_1 == 0:
                maj_ele_1 = i
                count_1 = 1
            elif count_2 == 0:
                maj_ele_2 = i
                count_2 = 1
            else :
                count_1 -= 1
                count_2 -= 1

        result = []

        if nums.count(maj_ele_1) > n // 3:
            result.append(maj_ele_1)
        if maj_ele_1 != maj_ele_2 and nums.count(maj_ele_2) > n // 3:
            result.append(maj_ele_2)

        return result

# In one array two elements can present having occurernce of greater than n/3
# Use two candidate , use two count
'''
Go through with for loop first compare maj_ele_1 and 2 is equals to i, if yes then inc by 1 count
if count_1 and count_2 is zero then choose next candidate
and if no mach with maj_ele_1 and 2 then dec count by 1
at last use one more memory result in this append only elements than appear more than n//3 times

Example 1:
Input: nums = [3,2,3]
Output: [3]

Example 2:
Input: nums = [1]
Output: [1]

Example 3:
Input: nums = [1,2]
Output: [1,2]

'''
