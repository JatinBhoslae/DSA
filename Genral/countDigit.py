class Solution:
    def countDigit(self, n):
        return len(str(abs(n)).replace(".", ""))
    
s = Solution()
print(s.countDigit(100.5))

class Solution:
    def countDigit(self, n):
        number = str(abs(n))
        return len(number)

class Solution:
    def countDigit(self, n):
        n = abs(n)

        if n == 0:
            return 1

        count = 0

        while n > 0:
            count += 1
            n //= 10

        return count