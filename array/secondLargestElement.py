class Solution:
    def secondLargestElement(self, nums):
        large = nums[0] 
        second = -1
        
        if len(nums) < 2:
            return -1
        
        for i in range (1,len(nums)):
            if nums[i]>large:
                second = large
                large = nums[i]
            elif nums[i] > second and nums[i] < large:
                second = nums[i]
        return second
    
s = Solution()
print(s.secondLargestElement(nums = [10,8,9,7]))
# If the first number is largest then it never enter in the if condition -> nums[i] != large
# and if any second largest number is thier further in array -> nums[i] > second
# That's why in elif first check num[i] > second 
# Ex . nums = [10,8,9,7]
# step 1 : large = 10
            # seconf = -1
        # If  8 > 10  --> no
            # 8 > -1  -->yes and 8 != 10 -->yes
            # second = 8
            
# step 2 : large = 10
        # second = 8
        # If 9 > 10  --> no
            # 9 > 8  -->yes and 9 != 10 -->yes
            # second = 9
