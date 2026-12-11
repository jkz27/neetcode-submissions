class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        # m = number of rows, n = number of columns
        m, n = len(matrix), len(matrix[0])
        self.region_sum_matrix = [[0 for _ in range(n)] for _ in range(m)]
        # compute prefix sum of first row
        row_total = col_total = 0
        for j in range(n):
            row_total += matrix[0][j]
            self.region_sum_matrix[0][j] = row_total

        # compute prefix sum of first col
        for i in range(m):
            col_total += matrix[i][0]
            self.region_sum_matrix[i][0] = col_total

        # start compute inner boxes sum = [i - 1][j] + [i][j - 1] - [i-1][j-1]
        for i in range(1, m):
            for j in range(1, n):
                self.region_sum_matrix[i][j] = (
                    self.region_sum_matrix[i - 1][j]
                    + self.region_sum_matrix[i][j - 1]
                    + matrix[i][j]
                    - self.region_sum_matrix[i - 1][j - 1]
                )

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        top_region = self.region_sum_matrix[row1 - 1][col2] if row1 > 0 else 0
        left_region = self.region_sum_matrix[row2][col1 - 1] if col1 > 0 else 0
        overlapped_region = self.region_sum_matrix[row1 - 1][col1 - 1] if (col1 > 0 and row1 > 0) else 0
        return self.region_sum_matrix[row2][col2] - top_region - left_region + overlapped_region


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)


# Attempt 1 — Original Thought Process
# Intuition
"""
This is a variation of a prefix sum problem. In the 1D array we can compute the prefix sum of the array. The 2D array is multiple (more rows) of 1D array.

So if for each row we compute the prefix sum, the sum of the region defined by upper left corner and lower right corner is essentialy the sum of the column from col2 for row2-row1 many rows.

So this essentialy runs in O(m) space at worst.

But if we calcualte each block as its left and top adj sum adj block - its top left diagnol block we can keep the running sum of the whole region. Need to ensure first col and first row is handled correctly no index out of bound.

"""

# Approach:
# Algo
"""

"""

# Time
"""

"""

# Space
"""

"""
