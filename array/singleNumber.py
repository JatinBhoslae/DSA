class Solution(object):
    def singleNumber(self, nums):
        result = 0
        for i in nums:
            result ^= i
        return result

s = Solution()
print(s.singleNumber(nums = [4, 1, 2, 1, 2]))

# Here all the numbers are exactly occurs twice and only one number is occur once
# Start with result = 0
# Go through with loop 
# and use XOR operator result = result ^ i  where, i is numbers in the array 



# By using Time Complexity of O(logn)
# But array is required sorted 
class Solution(object):
    def singleNonDuplicate(self, nums):
        low = 0
        high = len(nums) - 1

        while low < high:
            mid = (low + high) // 2
            if mid % 2 == 0 :
                if nums[mid] == nums[mid+1]:
                    low = mid + 2
                else:
                    high = mid
            else:
                if nums[mid] == nums[mid-1]:
                    low = mid + 1
                else:
                    high = mid 
        return nums[low]


'''
You are given a sorted array consisting of only integers where every element appears exactly twice, 
except for one element which appears exactly once.
Return the single element that appears only once.
Your solution must run in O(log n) time and O(1) space.

Example 1:
Input: nums = [1,1,2,3,3,4,4,8,8]
Output: 2
Example 2:
Input: nums = [3,3,7,7,10,11,11]
Output: 10
'''

'''
Indices:
0 1 2 3 4 5 6 7 8
1 1 2 2 3 4 4 5 5
Notice: Before the single element
Pairs start at even indices:

(0,1) -> 1,1
(2,3) -> 2,2
After the single element
Pairs start at odd indices:

(5,6) -> 4,4
(7,8) -> 5,5
This shift happens because one element appears only once.


First Iteration
low = 0
high = 8
mid = 0 + 8 // 2 = 4

mid is even
check nums[mid] == nums[mid + 1] --> 3 == 4 --> False
so that mean pair sucture is already broken , cz we know that pair is stared at even indix and end at odd index
so consective even - odd pair must be same if not sucture is broken
that mean we can say that single number is on left side 
so we just change high = mid
not high = mid - 1 --> cz, mid number is can aslo be signle number

In opposite nums[mid] == nums[mid + 1] is equal that stucture is preserve,
then we can say that , signle number is on right side
so we just change low = low + 2 , why +2 cz that checked even odd pair is same so we know it can't be single number 
that's why low is directly update to further even index


Second Iteration
low = 0
high = 4 --> mid
mid = 0 + 4 // 2 = 2

again, mid is even
check nums[mid] == nums[mid + 1] --> 2 == 2 --> True 
so single number is on right side
so we update low = mid + 2 = 4

now, low = 4
and high = 4
which stops the loop 
so its return nums[low] or nums[high]

'''
'''
For odd index of mid 
Indices:
0 1 2 3 4  5  6 
3 3 7 7 10 11 11
Notice: Before the single element
Pairs start at even indices:
(0,1) -> 3,3
(2,3) -> 7,7

After the single element
Pairs start at odd indices:
(5,6) -> 11.,11
This shift happens because one element appears only once.

First Iteration
low = 0
high = 6
mid = 0 + 6 // 2 = 3

mid is odd
so we applying alost same rules just we check 
nums[mid] == nums[mid - 1] --> 7 == 7 --> True --> cz, in odd index pair is end 
structure is perserve that mean single number is on right side
so we update low = mid + 1 --> now in this case we update +1 cz we at odd index and in even index new pair will start

Indices:
4  5  6
10 11 11

Second Iteration
low = 4 --> mid + 1 --> 3 + 1
high = 6
mid = 4 + 6 // 2 = 5

again mid is odd 
check nums[mid] == nums[mid - 1] --> 10 == 11 --> False
Structure is break , so we can say that sigle number is in left side
so we update high = mid --> high = 5

Indices:
4  5  
10 11
Third Iteration
low = 4
high = 5
mid = 4 + 5 // 2 = 4

mid is even 
check nums[mid] == nums[mid + 1] --> 10 == 11 --> False
that mean single number is on left side
so we update high = mid  = 4

now, low = 4
and high = 4
so, stop the loop 
and return nums[low] or nums[high]
'''


