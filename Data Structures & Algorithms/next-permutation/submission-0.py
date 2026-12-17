class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        # 1. Find the rightmost pivot.
        pivot = -1

        for i in reversed(range(len(nums))):
            if i > 0 and nums[i - 1] < nums[i]:
                pivot = i - 1
                break

        # 2. Find and swap the smallest greater successor.
        if pivot != -1:
            for i in range(len(nums) - 1, pivot, -1):
                if nums[i] > nums[pivot]:
                    nums[i], nums[pivot] = nums[pivot], nums[i]
                    break

        # 3. Reverse the suffix in-place.
        l, r = pivot + 1, len(nums) - 1

        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1


# Pattern: Greedy / In-place Rearrangement
# Problem Type: Next Lexicographical Permutation
# Variant: Rightmost Pivot + Successor + Reverse Suffix
# Approach: Right-to-left Scan + Swap + Two Pointers
# Time: O(n)
# Space: O(1) Auxiliary
# URL: https://leetcode.com/problems/next-permutation/

# Intuition
"""
Lexicographical order is determined by the first different element.

To find the next greater permutation:
1. Preserve the longest possible prefix.
2. Increase the rightmost possible element by the smallest amount.
3. Minimize the remaining suffix.

Example:
[1, 3, 5, 4, 2]
    ^
    Pivot = 3

Successor = 4

Swap:
[1, 4, 5, 3, 2]

Reverse Suffix:
[1, 4, 2, 3, 5]
"""

# Invariant
"""
1. Find Pivot:
   The scanned suffix is non-increasing.

   A non-increasing suffix is already its largest permutation,
   so we must increase an element to its left.

2. Find Successor:
   Since the suffix is non-increasing, the first element
   greater than the pivot when scanning from the right
   is the smallest valid greater element.

3. Reverse Suffix:
   After swapping, the suffix remains non-increasing.

   Reversing produces ascending order, giving the
   smallest possible suffix without sorting.
"""

# Note
"""
- Use strict comparisons (< and >) to handle duplicates.
- If pivot == -1, the entire array is non-increasing.
  Reverse the entire array to obtain the smallest permutation.
- pivot + 1 == 0 when pivot == -1, so no special reversal
  branch is required.
- Three sequential O(n) operations are O(n), not O(n^2).
- Backtracking generates permutations; this Greedy algorithm
  directly constructs the next permutation.
- For n distinct elements, there are n! permutations.
"""

# Conclusion
"""
Mental Model:
Preserve the longest prefix -> smallest possible increase
-> minimize the suffix.

Optimal: O(n) Time / O(1) Auxiliary Space.

Learning Status:
Solution Reviewed -> Reimplemented (Code Review Pass).

Next Review:
P1 - Closed-book implementation and correctness explanation.
"""