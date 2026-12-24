
class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        ns, nt = len(s), len(t)

        # Normalize: always make s shorter or equal
        if ns > nt:
            return self.isOneEditDistance(t, s)

        if nt - ns > 1:
            return False

        for i in range(ns):
            if s[i] != t[i]:
                # Replace: skip one character in both strings
                if ns == nt:
                    read = i + 1
                    while read < ns:
                        if s[read] != t[read]:
                            return False
                        read += 1
                    return True

                # Insert: skip one character in the longer string
                else:
                    read = i
                    while read < ns:
                        if s[read] != t[read + 1]:
                            return False
                        read += 1
                    return True

        # No mismatch: exactly one trailing insertion
        return nt - ns == 1


# Pattern: Two Pointers / String Comparison
# Problem Type: Exactly One Edit Distance
# Variant: First Mismatch + Suffix Comparison
# URL: https://leetcode.com/problems/one-edit-distance/


# Conclusion
"""
Find the first mismatch, consume the one allowed edit,
then verify that all remaining characters match.

Time: O(n + m)
Auxiliary Space: O(1)
"""


# Intuition
"""
Only three operations are allowed:
1. Insert one character.
2. Delete one character.
3. Replace one character.

Insert and Delete are symmetric.

Normalize the inputs so len(s) <= len(t).
This removes the need for a separate Delete case.

At the first mismatch:
- Equal lengths: Replace one character.
- Different lengths: Skip one character in t.

After the first mismatch, no additional edits are allowed.
"""


# Approach
"""
1. Normalize inputs: len(s) <= len(t).

2. If length difference > 1, return False.

3. Scan both strings until the first mismatch.

4. At the first mismatch:
   - Equal length: compare suffixes starting at i + 1.
   - s shorter: compare s[i:] with t[i + 1:].
   Use pointers instead of slicing for O(1) extra space.

5. If no mismatch exists:
   Return True only if the lengths differ by exactly one.
"""


# Invariant
"""
Before the first mismatch, both strings have an
identical prefix.

The first mismatch consumes the only allowed edit.

After that, all remaining characters must match exactly.
"""


# Time Complexity: O(n + m)
"""
Each character is compared at most a constant number
of times.

The first scan finds the mismatch.
The suffix scan verifies the remaining characters.

Therefore, total time is O(n + m).
"""


# Auxiliary Space Complexity: O(1)
"""
Only a constant number of pointers and variables.

No string slicing or additional arrays.

The optional argument-swap recursion adds at most
one extra stack frame, so auxiliary space remains O(1).
"""


# Attempt & Counterexample
"""
Attempt 1 — Hash Map

Initially considered counting character frequencies.

Counterexample:
s = "ab"
t = "ba"

Both have identical frequencies, but require two edits.

Lesson:
Edit Distance depends on character order, not frequency.


Attempt 2 — Two Pointers + Mismatch Flag

Used separate pointers for s and t.

At mismatch:
- s shorter: advance t pointer.
- s longer: advance s pointer.
- Equal lengths: advance both pointers.

Initial bugs:
1. Only checked s pointer boundary.
2. Did not handle trailing Insert/Delete.

Fix:
Check both pointer boundaries and handle
the remaining character after the scan.


Attempt 3 — First Mismatch

Normalized inputs so s is never longer than t.

Bug:
    self.isOneEditDistance(t, s)

Missing return meant the original function
continued with the old string lengths.

Fix:
    return self.isOneEditDistance(t, s)

Alternative:
    s, t = t, s
    ns, nt = nt, ns
"""


# Note / Key Takeaways
"""
1. Character frequency cannot determine Edit Distance.

2. Normalize symmetric cases to reduce branches.

3. First mismatch consumes the only allowed edit.

4. Exactly One Edit is different from At Most One Edit.

5. Equal length -> Replace.
   Different length -> Insert/Delete.

6. A trailing extra character also counts as an edit.

7. Python slicing creates O(n) extra space.
   Explicit index comparison preserves O(1).

8. A recursive argument swap must return its result.
"""


# Follow-ups
"""
1. Explain why Insert and Delete are symmetric.

2. Compare Boolean Flag vs First Mismatch approaches.

3. Implement both versions without string slicing.

4. Test:
   s = "",    t = ""
   s = "",    t = "a"
   s = "abc", t = "abc"
   s = "abc", t = "abcd"
   s = "ab",  t = "ba"
   s = "abc", t = "axbc"
"""
