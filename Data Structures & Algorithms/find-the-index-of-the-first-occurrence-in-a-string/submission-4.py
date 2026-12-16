class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        needle_length = len(needle)
        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i] == needle[0]:
                scan_count = 1
                for j in range(1 ,len(needle)):
                    if haystack[i + j] == needle[j]:
                        scan_count += 1
                    else:
                        break
                if scan_count == needle_length:
                    return i
        
        return -1 
                
                
                        