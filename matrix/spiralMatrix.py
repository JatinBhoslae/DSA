class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        result = []

        top = 0
        bottom = len(matrix) - 1        # len(matrix) return number of rows
        left = 0
        right = len(matrix[0]) - 1      # matrix[0] represent the first row and then len(matrix[0]) tells how many elements present in the first row so eventually it return number of column in matrix

        while top <= bottom and left <= right :

            for i in range (left , right + 1):
                result.append (matrix[top][i])
            top += 1

            for i in range (top , bottom + 1):
                result.append (matrix[i][right])
            right -= 1

            if top <= bottom:
                for i in range (right , left-1, -1):
                    result.append (matrix[bottom][i])  
                bottom -= 1

            if left <= right:
                for i in range (bottom , top-1, -1):
                    result.append (matrix[i][left])
                left += 1
        return result 

'''
You are given a 2D matrix. You need to return all its elements in clockwise spiral order.

Example:
Input:
matrix =[
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
        ]
Output:
[1, 2, 3, 6, 9, 8, 7, 4, 5]

## Logic
1. Create four boundaries: top, bottom, left, and right.
    top	    First remaining row
    bottom	Last remaining row
    left	First remaining column
    right	Last remaining column
2. Traverse the top row from left to right and increase top.
3. Traverse the right column from top to bottom and decrease right.
4. If rows are remaining, traverse the bottom row from right to left and decrease bottom.
5. If columns are remaining, traverse the left column from bottom to top and increase left.
6. Repeat these steps until the boundaries cross.
Remember the direction:

(→ Right) → (↓ Down) → (← Left) → (↑ Up)

Important conditions:
- top <= bottom checks whether rows remain.
- left <= right checks whether columns remain.
'''