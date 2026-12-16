class Solution:    
    def lengthOfLastWord(self, s: str) -> int:
        substrings = s.split()
        return len(substrings[len(substrings) - 1])

# Time: O(n)
# Space: O(n) at worst 