class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 0: return ""
        if len(strs) == 1: return strs[0]
        shortest, shortest_index = 201, 0
        for i in range(len(strs)):
            length = len(strs[i])
            if length < shortest:
                shortest = length
                shortest_index = i
        
        output = ""
        short_string = strs[shortest_index]
        
        for i in range(len(short_string)):
            for compare_string in strs:
                if short_string[i] == compare_string[i]:
                    continue
                else:
                    return output
            output += short_string[i]
        
        return output

# Intuition
"""
The prefix is determined by the shortest string and can compare with any longer string.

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
