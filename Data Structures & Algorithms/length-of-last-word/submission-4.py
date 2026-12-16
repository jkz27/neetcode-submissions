class Solution:    
    def lengthOfLastWord(self, s: str) -> int:
        count = 0
        for i in reversed(range(len(s))):
            char = s[i]
            if char != " ":
                count += 1
            elif count > 0:
                break
        
        return count
# Time: O(n)
# Space: O(1) 