class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_length, t_length = len(s), len(t)
        if s_length != t_length: return False 
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        
        for char in t:
            char_freq = freq.get(char, 0)
            if char_freq == 0: return False
            freq[char] -= 1
        
        return True

# Attempt 1 — Original Thought Process
# Preserve my original reasoning and code without rewriting.
# Intuition
"""
Use a Hashmap to track the freq of each char of the first string. Then iterate though the second string to decrement the count. If the count is negative or char doesn't exist return false, if succesfully traverse the string return true

"""

# Approach:
# Algo
"""

"""

# Time
"""
O(m + n) m being length of first string, n being length of second string 
"""

# Space
"""
O(m) m being the first string.
"""