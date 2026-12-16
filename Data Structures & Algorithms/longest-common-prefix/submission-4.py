class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        for i in range(len(strs[0])):
            char = strs[0][i]

            for j in range(1, len(strs)):
                s = strs[j]

                if i >= len(s) or s[i] != char:
                    return res

            res += char

        return res


# Approach: Vertical Scanning
# Algo
"""
1. Use the first string as the reference.
2. Iterate through each character position i.
3. Compare the character with every other string.
4. If any string ends or has a mismatch, return res.
5. Otherwise, append the character after all strings match.
6. Return res if the entire first string is a common prefix.

Invariant:
Before processing index i, res is the common prefix
shared by all strings for positions [0, i).
"""


# Intuition
"""
A common prefix must match at the same character
position across every string.

Compare strings vertically, one position at a time.

The first mismatch determines the end of the
longest common prefix.

Using the first string as the reference avoids
searching for the shortest string beforehand.
"""


# Time
"""
O(n * m) character comparisons.

n = number of strings
m = length of the first string

Python string concatenation may introduce additional
copying overhead, giving a conservative worst-case
bound of O(n*m + m^2) for this exact implementation.
"""


# Space
"""
O(1) auxiliary space, excluding the returned string.

Only a constant number of variables are used.
The output string can contain up to O(m) characters.
"""


# Conclusion
"""
Vertical Scanning compares the same character position
across all strings.

Only append a character after every string matches.
Return immediately at the first mismatch.
"""