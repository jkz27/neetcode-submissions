class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        leftSum = 0
        for i in range(len(nums)):
            rightSum = total - leftSum - nums[i]
            if leftSum == rightSum:
                return i
            leftSum += nums[i]

        return -1

# Intuition
"""
A pivot has equal sums on its left and right.
Use Prefix Sum to calculate both sides efficiently.
Optimize space by tracking only the total and running left sum.
"""

# Approach 1: Padded Prefix Sum — O(n) Space
# Algo
"""
1. Build prefixSum with n + 1 elements, starting with 0.
   prefixSum[i + 1] = prefixSum[i] + nums[i]
2. For each index i:
   leftSum = prefixSum[i]
   rightSum = prefixSum[n] - prefixSum[i + 1]
3. Return the first index where leftSum == rightSum.
4. Otherwise return -1.

Key: prefixSum[i] excludes nums[i], while
prefixSum[i + 1] includes it.
"""

# Time
"""
O(n) - Build prefix sums + find pivot.
"""

# Space
"""
O(n) - Prefix Sum array.
"""


# Approach 2: Running Left Sum + Total Sum (Optimal)
# Algo
"""
1. Calculate total = sum(nums).
2. Initialize leftSum = 0.
3. For each index i:
   rightSum = total - leftSum - nums[i]
   If leftSum == rightSum, return i.
   Otherwise, update leftSum += nums[i].
4. Return -1 if no pivot exists.

Invariant: leftSum contains only elements before index i.
Update leftSum AFTER comparison to exclude the pivot.
"""

# Time
"""
O(n) - One pass for total, one pass to find pivot.
"""

# Space
"""
O(1) - Only total, leftSum, and rightSum variables.
"""