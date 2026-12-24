class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        ns, nt = len(s), len(t)

        # Always make s equal or shorter length
        if ns > nt:
            return self.isOneEditDistance(t, s)

        if nt - ns > 1:
            return False 
        
        for i in range(ns):
            if s[i] != t[i]:
                if ns == nt:
                    read = i + 1
                    while read < ns:
                        if s[read] != t[read]:
                            return False
                        read += 1
                    return True
                else:
                    read = i
                    while read < ns:
                        if s[read] != t[read + 1]:
                            return False
                        read += 1
                    return True
        
        return nt - ns == 1

        