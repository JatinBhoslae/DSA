# class Solution:
#     def isArmstrong(self, n):
#         if n < 0:
#             return False
#         orignal_num = n
#         armstrong = 0
#         no_of_digit = len(str(n))
#         while n>0:
#             m = n%10
#             armstrong = armstrong + m**no_of_digit
#             n = n//10
#         return armstrong == orignal_num

class Solution:
    def isArmstrong(self, n):
        if n < 0:
            return False
        num = n
        amrstrong = 0
        no_of_digits = len(str(n))
        while n > 0:
            m = n % 10 
            amrstrong = amrstrong + m ** no_of_digits
            n =n //10
        return amrstrong == num 

s = Solution()
print(s.isArmstrong(153))
print(s.isArmstrong(547))
print(s.isArmstrong(1634))