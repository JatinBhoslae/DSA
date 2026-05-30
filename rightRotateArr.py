class Solution(object):
    def rotate(self, nums):
        n = len(nums)
        last = nums[n-1]
        for i in range(n-1,0,-1):
            nums[i] = nums[i-1]
        nums[0] = last
        return nums
s = Solution()
print(s.rotate([1,2,3,4]))

s = Solution()
print(s.rotate([1,2,3,4,5,6]))

'''
First stores the last element in temp location 
then store the prvious value into to the current location
nums[i] = nums[i-1]
and at last sotre the last element in the first location nums[0] that is save in the temp location
'''
