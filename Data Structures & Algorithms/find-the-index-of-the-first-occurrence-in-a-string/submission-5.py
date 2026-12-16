class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n, m = len(haystack), len(needle)

        for i in range(n - m + 1):
            if haystack[i] != needle[0]:
                continue

            matched = 1

            for j in range(1, m):
                if haystack[i + j] != needle[j]:
                    break
                matched += 1

            if matched == m:
                return i

        return -1


# Approach: Naive String Matching (Brute Force)
# Algo
"""
1. Iterate through every valid starting index in haystack.
2. Skip positions that do not match needle[0].
3. Compare the remaining characters one by one.
4. Return the starting index if all characters match.
5. Otherwise, try the next starting position.
6. Return -1 if no match is found.

Invariant:
Every starting position before i has already been
checked and cannot contain a complete match.

Boundary:
The last valid starting index is n - m.
Therefore, use range(n - m + 1).
"""


# Intuition
"""
A substring match can begin at any valid starting index.

Each candidate must be checked independently.
This guarantees that overlapping matches are not missed.

The first complete match is the correct answer
because starting positions are checked from left to right.
"""


# Time
"""
O(n * m) worst case.

n = len(haystack)
m = len(needle)

There are at most n - m + 1 starting positions.
Each candidate may require up to m comparisons.

More precisely: O((n - m + 1) * m) when n >= m.
"""


# Space
"""
O(1) auxiliary space.

Only a constant number of variables are used.
No additional arrays or substrings are created.
"""


# Conclusion
"""
Brute Force is sufficient for this problem.

Key Takeaways:
- Check every valid starting position.
- Do not skip overlapping candidates.
- Understand the n - m + 1 loop boundary.
- O(n * m) time and O(1) auxiliary space.

KMP: Optional advanced follow-up, not required now.
"""