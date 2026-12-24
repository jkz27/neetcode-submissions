class Solution:
    def addBoldTag(self, s: str, words: List[str]) -> str:
        n = len(s)
        bold = [False] * n
        # 1. Figure out which indexes needs to be bolded
        for i in range(n):
            for word in words:
                if s.startswith(word, i):
                    for j in range(i, i + len(word)):
                        bold[j] = True
                    
        
        # 2. Iterate through the indexes and check which boundary indexes for assertion
        result = []
        b_tag, b_close_tag = '<b>', '</b>'
        for i in range(n):
            # Start of the sequence
            if bold[i] and (i == 0 or not bold[i - 1]):
                result.append(b_tag)
            
            result.append(s[i])
            
            if bold[i] and (i == n - 1 or not bold[i + 1]):
                result.append(b_close_tag)

        return "".join(result)

        