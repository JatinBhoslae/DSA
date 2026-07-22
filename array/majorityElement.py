class Solution(object):
    def majorityElement(self, nums):
        majority = nums[0]
        max_count = 0
        for i in range(len(nums)):
            count = 1
            for j in range(i+1,len(nums)):
                if nums[i] == nums[j]:
                    count +=1
            if count > max_count:
                max_count = count
                majority = nums[i]
        return majority

s = Solution()
print(s.majorityElement([5,6,3,7,5,6,4]))

class Solution(object):
    def majorityElement(self, nums):
        max_count_num = nums[0]
        count = 0
        for i in nums:
            if count == 0:
                max_count_num = i
                count += 1
            elif max_count_num == i:
                count += 1
            else:
                count -= 1
        if nums.count(max_count_num) > len(nums) // 2:
            return max_count_num
        else:
            return "No majority"
        
    ''' freq = 0
        for num in nums:
            if num == candidate:
                freq += 1

        if freq > len(nums)//2:
            return candidate
        else:
            return "No majority"
    '''     # If we can not use count 

s = Solution()
print(s.majorityElement([5,6,3,7,5,6,4,5]))

'''
Steps - 
count == 0 → pick new candidate
same → count++
different → count--

Final Check
nums.count(candidate) > n//2

Summary
cancel pairs → keep candidate → verify
'''
