
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows > len(s):
            return s

        rows = [[] for _ in range(numRows)]

        currRow = 0
        direction = 1

        for char in s:
            rows[currRow].append(char)

            if currRow == numRows - 1:
                direction = -1
            elif currRow == 0:
                direction = 1

            currRow += direction

        return "".join(word for row in rows for word in row)


# Pattern: Simulation / String Building
# Problem Type: Zigzag Conversion
# Variant: Direction-based Simulation
# Difficulty: Medium
# URL: https://leetcode.com/problems/zigzag-conversion/

# Conclusion
"""
Use currentRow + direction to simulate the Zigzag traversal.

Preferred: Direction-based Simulation.
Alternative: Zig/Zag Phase Simulation (my independent approach).

Time: O(n)
Auxiliary Space: O(n)
"""


# Intuition
"""
The Zigzag pattern moves between rows in two directions:

    +1: Downward
    -1: Upward

Instead of calculating the length of each Zig/Zag phase,
track the current row and direction.

When reaching the bottom row, move upward.
When reaching the top row, move downward.

Store characters by row, then concatenate the rows.
"""


# Approach
"""
1. Return s when numRows == 1 or numRows > len(s).

2. Initialize numRows independent lists.

3. Track two states:
   - currRow: row for the current character.
   - direction: +1 (down) or -1 (up).

4. For each character:
   - Append it to rows[currRow].
   - Reverse direction at the top/bottom boundary.
   - Update currRow += direction.

5. Flatten all row lists into the final string.
"""


# Invariant
"""
Before processing each character:

currRow points to the correct row for that character.

After appending:
- Change direction when at the first or last row.
- Update currRow to the row for the next character.

This prevents currRow from going out of bounds.
"""


# Example
"""
s = "PAYPALISHIRING"
numRows = 4

Row indices:
0 -> 1 -> 2 -> 3 -> 2 -> 1 -> 0 -> 1 ...

Zigzag:

P     I     N
A   L S   I G
Y A   H R
P     I

Rows:
0: PIN
1: ALSIG
2: YAHR
3: PI

Output: "PINALSIGYAHRPI"
"""


# Time Complexity: O(n)
"""
Each character is appended to exactly one row.

list.append() is amortized O(1).
Flattening the rows using join() takes O(n).

Total: O(n).
"""


# Auxiliary Space Complexity: O(n)
"""
The 2D list stores n characters in total.

The number of row lists is at most n for the
non-trivial case.

Total auxiliary space: O(n).
The returned string also occupies O(n).
"""


# Attempt & Counterexample
"""
Attempt 1: Independent Zig/Zag Phase Simulation

- Observed the repeating pattern:
  Down numRows, Up numRows - 2.
- Implemented separate loops for each phase.
- Algorithm was correct.
- Initially used string += for each row.
- Changed row storage to list[str] and append()
  to guarantee O(n) time.


Attempt 2: Direction-based Simulation

Bug 1:
    rows = [[""] * numRows]

This creates one inner list, not numRows lists.

Fix:
    rows = [[] for _ in range(numRows)]


Bug 2:
    rows[currRow].append[char]

append is a method.

Fix:
    rows[currRow].append(char)


Bug 3:
    direction += 1

Direction represents a state, not a counter.
It must remain either +1 or -1.

Counterexample:
    currRow = 0
    direction = 1
    direction += 1  # becomes 2; skips Row 1

Fix:
    direction = 1


Important Boundary:
Check top/bottom BEFORE currRow += direction.

Otherwise, the pointer may move outside valid rows.
"""


# Note / Key Takeaways
"""
1. Simulation can model a repeating pattern using states.

2. A direction variable (+1/-1) can replace
   multiple phase-specific loops.

3. Direction changes only at boundaries.

4. Use list.append(), not repeated string +=,
   for predictable O(n) string building.

5. Nested loops do not automatically mean O(n^2).
   Count total processed characters.

6. Prefer the simpler Direction-based version,
   but retain Zig/Zag phases as a valid alternative.
"""


# Follow-ups
"""
1. Explain why direction must change before currRow moves.

2. Dry-run numRows = 2, 3, and 4.

3. Derive the cycle length:
   2 * numRows - 2.

4. Reimplement Direction-based Simulation
   independently during spaced repetition.
"""
