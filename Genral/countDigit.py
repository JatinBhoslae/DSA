class Solution:
    def countDigit(self, n):
        return len(str(abs(n)).replace(".", ""))
    
s = Solution()
print(s.countDigit(100.5))

