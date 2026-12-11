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

# Intuition
"""
Extend 1D Prefix Sum to 2D.
Row-wise Prefix Sum requires O(m) per query.
Precompute each top-left rectangle sum for O(1) queries.
"""

# Approach: 2D Prefix Sum + Inclusion-Exclusion
# Algo
"""
1. Initialize an m x n prefix sum matrix.
2. Compute the first row and first column separately.
3. For each inner cell:
   P[i][j] = matrix[i][j] + top + left - top_left
   Subtract top_left because it was counted twice.
4. For each query:
   result = bottom_right - top - left + overlap
   Add overlap back because it was subtracted twice.
5. Handle missing regions (row1=0 or col1=0) as 0.
"""

# Time
"""
Initialization: O(m * n)
sumRegion: O(1)
"""

# Space
"""
O(m * n) - 2D Prefix Sum matrix.
O(1) auxiliary space per query.
"""
