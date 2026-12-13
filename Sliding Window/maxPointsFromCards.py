
class Solution(object):
    def maxScore(self, cardPoints, k):

        # Initially, take all k cards from the left
        points_left = sum(cardPoints[:k])
        # Store the initial score as the maximum
        max_points = points_left

        # Gradually replace left cards with right cards
        for i in range(1, k + 1):                   # start with 1 cz already in points_left we store first iteration as all card points from begenning

            # Remove one card from the left selection
            points_left -= cardPoints[k - i]

            # Add one card from the right selection
            points_left += cardPoints[-i]

            # Update maximum score
            max_points = max(max_points, points_left)

        return max_points


# Input
cardPoints = list(map(int, input().split()))
k = int(input())

# Execute
obj = Solution()
print(obj.maxScore(cardPoints, k))

'''
You are given an array cardPoints and an integer k.
- You can pick exactly k cards.
- You can pick cards only from the beginning or the end.
- Your task is to return the maximum possible sum of points.

Example 1:
Input: cardPoints = [1,2,3,4,5,6,1], k = 3
Output: 12
Explanation: After the first step, your score will always be 1. However, choosing the rightmost card first will maximize your total score. The optimal strategy is to take the three cards on the right, giving a final score of 1 + 6 + 5 = 12.

Example 2:
Input: cardPoints = [2,2,2], k = 2
Output: 4
Explanation: Regardless of which two cards you take, your score will always be 4.

Example 3:
Input: cardPoints = [9,7,7,9,7,7,9], k = 7
Output: 55
Explanation: You have to take all the cards. Your score is the sum of points of all cards.

## Logic / Approach  - #! Sliding Window 

1. Initially take all k cards from the left.
    - Calculate their sum and store it.
2. Store the initial maximum score as all cards from the left

3. Each iteration taking one more card from the right and removing one card from the left.
4. Remove the last selected card from the left.
    #! points_left -= cardPoints[k - i]
5. Add one card from the right.
    #! points_left += cardPoints[-i]
    
6. Update the maximum score.
7. Return the maximum score after checking all possible combinations.
'''
