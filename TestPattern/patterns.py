class Solution:
    def pattern1(self, n):
        for i in range(n):
            for j in range(n):
                print("*", end = "")
            print("\n")
s = Solution()
print(s.pattern1(n = 4))

class Solution:
    def pattern2(self, n):
        for i in range(n):
            for j in range(i+1):
                print("*", end = "")
            print("\n")


