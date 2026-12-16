class Solution:    
    def lengthOfLastWord(self, s: str) -> int:
        count = 0
        isLastword = False 
        for i in reversed(range(len(s))):
            char = s[i]
            # 1. If Starting with backspace, not last word yet skip
            if char == " " and not isLastword:
                continue
            # 2. First char found, counting
            elif char != " " and not isLastword:
                isLastword = True
                count += 1
            elif char != " " and isLastword:
                count += 1
            # 3. Next space found break
            else:
                break
        
        return count
# Time: O(n)
# Space: O(n) at worst 