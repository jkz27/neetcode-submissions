class Solution:
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        l, r = 0, len(s) - 1
        while l < r:
            s[l], s[r] = s[r], s[l]
            l += 1
            r -= 1
        
        l = r = 0
        while r < len(s):
            if r == len(s) - 1 or s[r + 1] == " ":
                local_r = r
                while l < local_r:
                    s[l], s[local_r] = s[local_r], s[l]
                    l += 1
                    local_r -= 1
                l = r + 2
            r += 1
        
                
        