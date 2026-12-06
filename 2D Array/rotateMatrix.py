class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]

        for i in range(n):
            matrix[i].reverse()
            
        return matrix

'''
You are given an n × n 2D matrix. Rotate the matrix 90 degrees clockwise.
- You must modify the original matrix.
- Do not create another matrix.
- Perform the rotation in-place.
Example:

Input:
matrix =[
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
        ]
Output:[
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3]
        ]
## Logic
We can solve this problem in two steps.

Step 1: Transpose the matrix
- Convert rows into columns.
- Swap matrix[i][j] with matrix[j][i].
- Start the inner loop from i + 1 to avoid swapping elements twice.
for i in range(n):    
    for j in range(i + 1, n):        
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

Step 2: Reverse each row
- After transposing, reverse every individual row.
- Use Python's .reverse() method.
- This gives us a 90° clockwise rotation.
for i in range(n):    
    matrix[i].reverse()


Important DSA pattern:
- 90° Clockwise = Transpose + Reverse Rows.
- 90° Anticlockwise = Transpose + Reverse Columns.
'''
# For reverse columns
# n = len(matrix)
# for j in range(n):
#     top = 0
#     bottom = n - 1

#     while top < bottom:
#         matrix[top][j], matrix[bottom][j] = matrix[bottom][j], matrix[top][j]

#         top += 1
#         bottom -= 1

# For reverse rows
# for i in range(n):
#     left = 0
#     right = n - 1

#     while left < right:
#         matrix[i][left], matrix[i][right] = matrix[i][right], matrix[i][left]

#         left += 1
#         right -= 1