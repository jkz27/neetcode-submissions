class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows > len(s):
            return s
        
        rows = [[] for _ in range(numRows)]

        currRow = 0 
        direction = 1

        # numOfRows = 4, index 0 1 2 3
        for char in s:
            rows[currRow].append(char)
            if currRow == numRows - 1:
                direction = -1
            elif currRow == 0:
                direction = 1
            currRow += direction
        
        return "".join(word for row in rows for word in row)




        


       
            



# Intuition
"""
so num of rows determines how many strings can exist at maximum if s.length > numRows. And the pattern follows by number of rows, then number of rows - 2 then number of rows. In the example 4 2 4 2 2(only two items remaining) Second example, 5 3 5 1.

So we initialize an array, and initalze the array with the first num of rows element. Then goes by nums - 2 and nums order to append into them.

Concat the array and return as the final string.

This will be O(n) time and O(n) space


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