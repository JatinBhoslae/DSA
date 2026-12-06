class Solution(object):
    def getRow(self, rowIndex):
        """
        :type rowIndex: int
        :rtype: List[int]
        """
        result = []
        if rowIndex == 0:
            return [1]
        for i in range(rowIndex + 1):
            row = [1] * (i+1)
            for j in range(1, i):
                row[j] = result[i-1][j-1] + result[i-1][j]
            result.append(row)
        return row


'''
You are given a rowIndex. Return only that particular row of Pascal's Triangle.
Remember: Indexing starts from 0.

Example:
Input:
rowIndex = 3

Pascal's Triangle:
       1          Row 0
      1 1         Row 1
     1 2 1        Row 2
    1 3 3 1       Row 3

Output:
[1, 3, 3, 1]

##Logic
1. Create an empty list result to store all previously generated rows.
2. If rowIndex == 0, directly return [1] because the first row contains only one element.
3. Use an outer loop from 0 to rowIndex to generate each row.
4. For every iteration, create a new row filled with 1. The size of the row will be i + 1.
row = [1] * (i + 1)
5. The first and last elements are already 1, so calculate only the middle elements.
6. Use an inner loop starting from index 1 and ending before i.
7. Calculate each middle element by adding the two elements directly above it from the previous row.
row[j] = result[i-1][j-1] + result[i-1][j]
8. After calculating the row, append it to result so it can be used to generate the next row.
result.append(row)
9. Once the outer loop finishes, return row, which contains the required row.
'''
