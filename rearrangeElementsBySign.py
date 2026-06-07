class Solution(object):
    def rearrangeArray(self, nums):
        n = len(nums)
        j = 0       # Even Index
        k = 1       # Odd Index
        result = [0] * n
        for i in nums:
            if i > 0:       # Positive number
                result[j] = i
                j += 2
            else:           # Negatuve number
                result[k] = i
                k += 2
        return result
s = Solution()
print(s.rearrangeArray([-3,4,5,6,-6,-4]))

'''
Use 2 pointers for positions

result = [0] * n
Logic
j = 0 → even index → place positive
k = 1 → odd index → place negative

👉 Traverse array:

if positive → put at result[j], then j += 2
if negative → put at result[k], then k += 2
'''
