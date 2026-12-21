class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows > len(s):
            return s
        
        words = []
        for i in range(numRows):
            words.append([s[i]])

        index = numRows
        print(words)

        while index < len(s):
            # Next zig, where zag stops
            zig = index + numRows - 2
            wordIdx = numRows - 2
            while index < len(s) and index < zig:
                words[wordIdx].append(s[index])
                wordIdx -= 1
                index += 1
            print (words)
            # Next zag, where zig stops
            zag = index + numRows
            wordIdx = 0
            while index < len(s) and index < zag:
                words[wordIdx].append(s[index])
                wordIdx += 1
                index += 1
            print(words)
        return "".join(word for sublist in words for word in sublist)



       
            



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