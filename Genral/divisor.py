class Solution:
    def divisors(self, n):
        CF = []
        for i in range (1,n+1):
            if n % i == 0:
                CF.append(i)
        return CF

s = Solution()
print(s.divisors(36))

class Solution: 
    def divisor (self,n):
        CF = []
        i = 1
        while i * i <= n:
            if n%i == 0:
                CF.append(i)
                if i != n//i:
                    CF.append(n//i)
            i+=1
        CF.sort()
        return CF

s = Solution()
print(s.divisor(36))