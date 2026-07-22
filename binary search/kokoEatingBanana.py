# from math import ceil
class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        low = 1             # speed can not be zero
        high = max(piles)   # max speed 

        while low <= high:
            mid = (low + high) // 2
            total_hours = 0     # It saves total hours required to eat all bananas from the plies

            for i in range(len(piles)):
                total_hours += (piles[i] + mid - 1) // mid  # It first individual calculate how much required then and it up to the total_hours
                #total_hours += ceil(piles[i] / mid)
            if total_hours <= h:    # It check spedd in enpugh to eat all bananas while guards will return
                ans = mid              # If yes then store that speed and find any minimum speed is present
                high = mid - 1      
            else:
                low = mid + 1       # In else part, speed is not enough to eat all bananas while gaurd will return, so have to inc speed
        return ans       
        
# What are we searching for?
# We're searching for: Koko's eating speed (bananas/hour)
# Each hour, she chooses some pile of bananas and eats k bananas from that pile. 
# If the pile has less than k bananas, she eats all of them and will not eat any more bananas during this hour.
# Return the minimum (integer ans) speed such that she can eat all the bananas within h hours.
# The guards have gone and will come back in h hours.

'''
Example:
piles = [3,6,7,11]
h = 8

Possible speeds: 1, 2, 3, 4, 5, ... , 11
Minimum speed: 1
Maximum speed:11

That's why:
low = 1
high = max(piles)

Iteration 1
low = 1
high = 11
mid = 6

Hours:
3 -> 1
6 -> 1
7 -> 2
11 -> 2
Total: 6 hours

Since: 6 <= 8
Speed 6 works.
Store: ans = 6
Try smaller speed:
high = mid - 1 = 6 - 1 = 5

Iteration 2
low = 1
high = 5
mid = 3

Hours:
3 -> 1
6 -> 2
7 -> 3
11 -> 4
Total: 10 hours

Since: 10 > 8
Speed too slow.
Go right: low = mid + 1 = 3 + 1 = 4

Iteration 3
low = 4
high = 5
mid = 4

Hours:
3 -> 1
6 -> 2
7 -> 2
11 -> 3

Total: 8 hours
Since: 8 <= 8.
Speed 8 works.
Store: ans = 4

Try smaller speed:
high = mid - 1 = 4 - 1 = 3

Loop ends --> low <= high --> 4 is not less than equal to 3
Return: 4
'''
'''
1. Define search space.
2. Pick mid.
3. Check if mid is valid.
4. If valid:
    save answer
    search left
   else:
    search right
'''
