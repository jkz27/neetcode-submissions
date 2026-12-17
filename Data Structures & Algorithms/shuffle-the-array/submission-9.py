class Solution:
    def shuffle(self, nums: list[int], n: int) -> list[int]:
        base = 1001

        # 1. Encode each pair into the first half.
        # packed = x + y * base
        for i in range(n):
            nums[i] += nums[i + n] * base

        # 2. Unpack from right to left.
        j = 2 * n - 1

        for i in range(n - 1, -1, -1):
            x = nums[i] % base
            y = nums[i] // base

            nums[j] = y
            nums[j - 1] = x
            j -= 2

        return nums


# Pattern: In-place Rearrangement
# Approach: Arithmetic Packing + Reverse Unpacking
#
# Intuition:
# Store two values inside one integer using base encoding.
# Pack each (x, y) pair into the first half of nums.
# Unpack backward to avoid overwriting unread pairs.
#
# Encoding:
# packed = x + y * base
# x = packed % base
# y = packed // base
#
# Invariant:
# During unpacking, the processed suffix contains
# the correct shuffled values.
# Unprocessed packed pairs remain intact.
#
# Time: O(n)
# Auxiliary Space: O(1)
#
# Conclusion:
# Base encoding allows true in-place rearrangement
# when all original values are smaller than base.