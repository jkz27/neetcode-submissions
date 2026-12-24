class Solution:
    def addBoldTag(self, s: str, words: List[str]) -> str:
        bold_idxes = set()
        # 1. Figure out which indexes needs to be bolded
        for i in range(len(s)):
            for word in words:
                n_word = len(word)
                if s.startswith(word, i):
                    bold_idxes.update(range(i, i + n_word))
        
        # 2. Iterate through the indexes and check which boundary indexes for assertion
        result = []
        b_tag, b_close_tag = '<b>', '</b>'
        for idx in range(len(s)):
            # Start of the sequence
            if idx - 1 not in bold_idxes and idx in bold_idxes:
                result.append(b_tag)
            
            result.append(s[idx])
            
            if idx + 1 not in bold_idxes and idx in bold_idxes:
                result.append(b_close_tag)


        # If last index is also 
        return "".join(result)

        