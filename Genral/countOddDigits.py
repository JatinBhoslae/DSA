class Solution:
    def countOddDigit(self, n):
        count = 0
        num = str(abs(n))
        for i in num:
            if i.isdigit() and int(i) % 2 !=0:
                count += 1
        return count 

class Solution:
    def countOddDigit(self, n):
        n = abs(n)
        count = 0

        while n > 0:
            digit = n % 10

            if digit % 2 != 0:
                count += 1

            n //= 10

        return count