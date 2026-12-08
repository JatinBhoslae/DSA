class Solution:
    def largestDigit(self, n):
        num = str(abs(n))
        largest = num[0]

        for i in range(1, len(num)):
            if num[i] > largest:
                largest = num[i]

        return int(largest)