class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        k = k % len(nums)
        l, r = 0, len(nums) - 1

        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1

        l, r = 0, k - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1

        l, r = k, len(nums) - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1


# Pattern: In-place Rearrangement
# Problem Type: Array Rotation
# Variant: Three Reversals

# Approach:
# 1. Normalize k using k %= len(nums).
# 2. Reverse the entire array.
# 3. Reverse the first k elements.
# 4. Reverse the remaining n-k elements.

# Time: O(n)
# Space: O(1) auxiliary space

# Intuition:
# A right rotation transforms A + B into B + A.
# Reversing the entire array swaps the group positions
# but also reverses the order inside each group.
# Reversing each group restores its original order.

# Invariant:
# During each reversal, elements outside [l, r]
# have already reached their correct positions
# for that reversal operation.

# Conclusion:
# Three Reversals achieves in-place array rotation
# using Two Pointers and Swapping, without extra arrays.