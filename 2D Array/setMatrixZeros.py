class Solution():
    def setZeroes(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        rows = set()
        cols = set()    
            
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    rows.add(i)
                    cols.add(j)
                    
        for i in range(m):
            for j in range(n):
                if i in rows or j in cols:
                    matrix[i][j] = 0
        return matrix

s = Solution()
print(s.setZeroes(matrix = [
    [1,1,1],
    [1,0,1],
    [1,1,0]
]))

'''
You are given an m x n matrix.

If any element is 0, set its entire row and entire column to zero.

Conditions:
- Modify the original matrix.
- Do not create another matrix.
- Modify it in-place.

Example:
Input:
matrix =[    
        [1, 1, 1],    
        [1, 0, 1],    
        [1, 1, 1]
        ]
Output:[    
        [1, 0, 1],    
        [0, 0, 0],    
        [1, 0, 1]
        ]

## Logic (Using Two Sets)
We use two sets:
- rows → Stores indexes of rows containing zero.
- cols → Stores indexes of columns containing zero.
Step 1: Initialize two empty sets.
- Use sets to store unique row and column indexes.
Step 2: Find all original zeros.
- Traverse the entire matrix using nested loops.
- Whenever matrix[i][j] == 0, add i to rows and j to cols.
    For example, if zero is at (1, 1):
    rows = {1}cols = {1}
Step 3: Update the matrix.
- Traverse the matrix again.
- Check whether the current row index exists in rows or the column index exists in cols.
- If either condition is true, make that element zero.
'''