class Solution:
    def printNumbers(self, n):
        if n == 0:
            return

        self.printNumbers(n-1)
        print(n)
s = Solution()
s.printNumbers(10)

class Solution:
    def printNumberss(self, n):
        if n == 0:
            return
        
        print(n)
        self.printNumberss(n-1)

s = Solution()
s.printNumberss(10)