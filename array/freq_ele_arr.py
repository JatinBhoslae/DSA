class Solution:
    def countFrequencies(self, nums):
        arr=[]
        visited=[]

        for i in range(len(nums)):
            count=0
            if(nums[i]) not in visited:
                for j in range(len(nums)):
                    if nums[i]==nums[j]:
                        count+=1
                arr.append([nums[i], count]) 
                visited.append(nums[i]) 
        return arr
    
s=Solution()
print(s.countFrequencies([2,3,4,3,2,3,4,3,2,3,3]))