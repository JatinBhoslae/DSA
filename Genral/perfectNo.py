class Solution(object):
    def checkPerfectNumber(self, num):

        if num <= 1:
            return False
            
        sum = 0

        i = 1
        while i * i <= num:
            if num % i == 0:
                sum += i
                
                if i != num // i and num // i != num:
                    sum += num // i
            i += 1
        
        return sum == num

'''
A perfect number is a positive integer equal to the sum of all its positive divisors, excluding itself.

Example:
- 28 → divisors: 1, 2, 4, 7, 14
- Sum = 1 + 2 + 4 + 7 + 14 = 28
- Therefore, return True.

## Logic / Approach

0. If num less than or eual to 1

1. Initialize sum = 0 to store the sum of proper divisors.
2. Start checking divisors from i = 1.

3. Continue while i * i <= num, because divisors come in pairs.
4. If num % i == 0, then i is a divisor.
5. Add i to the sum.
6. Its paired divisor is num // i. Add it only if it is different from i and is not equal to num.
7. Increment i.

8. Finally, compare the divisor sum with num.
'''