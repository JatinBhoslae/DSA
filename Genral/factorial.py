class Solution:
    def factorial(self, n):
        if n < 0:
            return "Factorial not defined for negative numbers"
        if n == 0:
            return 1
        return n*self.factorial(n-1)

class Solution:
    def factorial(self, n):
        fact = 1

        for i in range(1, n + 1):
            fact = fact * i

        return fact