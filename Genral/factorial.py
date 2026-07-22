class Solution:
    def factorial(self, n):
        if n < 0:
            return "Factorial not defined for negative numbers"
        if n == 0:
            return 1
        return n*self.factorial(n-1)