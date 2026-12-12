class Solution(object):
    def countPrimes(self, n):
        """
        :type n: int
        :rtype: int
        """

        # If n is less than or equal to 2,
        # there are no prime numbers strictly less than n.
        if n <= 2:
            return 0

        # Assume every number from 0 to n-1 is prime initially.
        # True means prime, False means not prime.
        isPrime = [True] * n

        # 0 and 1 are not prime numbers.
        isPrime[0] = False
        isPrime[1] = False

        # Start checking from 2, the smallest prime number.
        i = 2

        # We only need to check factors up to the square root of n.
        while i * i < n:

            # If the current number is still True,
            # it is a prime number.
            if isPrime[i]:

                # Mark all multiples of i as False.
                # Start from i*i because smaller multiples
                # have already been marked by previous numbers.
                for j in range(i * i, n, i):
                    isPrime[j] = False

            # Move to the next number.
            i += 1

        # True is treated as 1 and False as 0.
        # Therefore, sum() counts all remaining prime numbers.
        return sum(isPrime)


# Take input from the user.
n = int(input("Enter n: "))

# Create an object of Solution class.
obj = Solution()

# Call the function and print the result.
result = obj.countPrimes(n)

print("Count of prime numbers:", result)

'''
- Given an integer n, count the total number of prime numbers strictly less than n.
- A prime number is a number greater than 1 that is divisible only by 1 and itself.
- Return the total count of prime numbers.
Example:
Input: n = 10O
Output: 4
Prime numbers: 2, 3, 5, 7

## Logic / Approach 

1. First, check whether n is less than or equal to 2.
    - If yes, return 0 because there are no prime numbers less than n.

2. Create a Boolean list of size n and initialize all elements as True.
    - Each index represents a number.
    - Initially, we assume every number is prime.
    #! isPrime = [True] * n

3. Mark index 0 and index 1 as False.
    - Because 0 and 1 are not prime numbers.

4. Initialize i = 2.
    - We start checking from 2 because it is the smallest prime number.
5. Run a while loop until i * i becomes greater than or equal to n.
    - We only need to process numbers up to the square root of n.
    - This is because every composite number has at least one factor less than or equal to its square root.
    #! while i * i < n:
6. Inside the while loop, check whether isPrime[i] is True.
    - If it is True, the current number is prime.
    - If it is False, it is already identified as a composite number, so skip it.
7. If the current number is prime, start marking all its multiples as False.
    - Start from i * i, not i * 2.
    - Smaller multiples have already been marked by previous prime numbers.
    #! for j in range(i * i, n, i):
8. For every multiple obtained from the inner loop, update its corresponding index to False.
    #! isPrime[j] = False

9. After processing all multiples of the current number, increment i by 1 and continue.

10. Once the while loop finishes, all composite numbers have been marked False.

11. Finally, use sum(isPrime) to count all remaining True values.
    - Python treats True as 1 and False as 0.
    - Therefore, the sum gives the total number of prime numbers.
'''
