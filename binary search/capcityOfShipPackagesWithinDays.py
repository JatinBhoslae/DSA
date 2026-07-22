class Solution(object):
    def shipWithinDays(self, weights, days):

        low = max(weights)
        high = sum(weights)
        ans = high

        while low <= high:
            mid = (low + high) // 2
            total = 0 
            day = 1

            for w in weights:
                if total + w > mid:
                    day += 1
                    total = w
                else:
                    total += w

            if day <= days:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans

# You are given a list of package weights and a number of days.
# You need to find the minimum ship capacity such that all packages can be shipped in order within the given number of days.

# Simple meaning:
# Each day, you load packages one by one in order.
# You cannot exceed the ship’s capacity in a single day.
# If adding a package exceeds capacity, you start a new day.

'''
A conveyor belt has packages that must be shipped from one port to another within days.
The ith package on the conveyor belt has a weight of weights[i]. 
Each day, we load the ship with packages on the conveyor belt (in the order given by weights). 
We may not load more weight than the maximum weight capacity of the ship.
Return the least weight capacity of the ship that will result in all the packages on the conveyor belt being shipped within days.

Example 1:
Input: weights = [1,2,3,4,5,6,7,8,9,10], days = 5
Output: 15
Explanation: A ship capacity of 15 is the minimum to ship all the packages in 5 days like this:
1st day: 1, 2, 3, 4, 5
2nd day: 6, 7
3rd day: 8
4th day: 9
5th day: 10

Note that the cargo must be shipped in the order given, 
so using a ship of capacity 14 and splitting the packages into parts like (2, 3, 4, 5), (1, 6, 7), (8), (9), (10) is not allowed.

Example 2:
Input: weights = [3,2,2,4,1,4], days = 3
Output: 6
Explanation: A ship capacity of 6 is the minimum to ship all the packages in 3 days like this:
1st day: 3, 2
2nd day: 2, 4
3rd day: 1, 4

Example 3:
Input: weights = [1,2,3,1,1], days = 4
Output: 3
Explanation:
1st day: 1
2nd day: 2
3rd day: 3
4th day: 1, 1
'''

'''
1. low = max(weights)
Minimum possible capacity must at least fit the heaviest package.
high = sum(weights)
Maximum capacity = ship everything in one day.
So we search answer between

2 . Answer variable
ans = high
Stores the best valid capacity found so far.
Initially assume worst case (all in one day)

3. Variables to count total weight and day count
total = 0
day = 1
total → current load in current day
day = 1 → start from first day

4.for w in weights: Iterate through each package in order (important constraint).
Check capacity limit
if total + w > mid: 
Meaning: If True
👉 If adding this package exceeds capacity
So, Start new day
day += 1
Increase day count

total = w --> This is cz, on privous day we can not ship this weight, so on the next day we start with this weight
Start new day with current package

5. If total + w <= mid --> continue loading
else:
    total += w
Add package to current day

6.Now final check feasibility if we use equal or less days then store the mid in ans 
and update high = mid - 1, for better answer --> better means they want minimum capcity in one day
and if it take more days than deadline then, it inc the weight per day by updating low = mid + 1

and last it return ans --> Which minimum capicity per day that are shiped then it shipped all the weights waithin deadline
'''