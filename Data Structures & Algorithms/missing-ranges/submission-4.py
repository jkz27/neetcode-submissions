class Solution:
    def findMissingRanges(
        self, nums: List[int], lower: int, upper: int
    ) -> List[List[int]]:
        if len(nums) == 0:
            return [[lower, upper]]

        missing_ranges = []

        # Beginning gap
        if lower < nums[0]:
            missing_ranges.append([lower, nums[0] - 1])

        # Middle gaps
        for i in range(len(nums) - 1):
            if nums[i + 1] - nums[i] > 1:
                missing_ranges.append(
                    [nums[i] + 1, nums[i + 1] - 1]
                )

        # Ending gap
        if upper > nums[-1]:
            missing_ranges.append([nums[-1] + 1, upper])

        return missing_ranges


# Approach: Gap Detection
# Algo
"""
1. If nums is empty, return the entire [lower, upper].
2. Check the gap before the first element.
3. Check gaps between consecutive elements.
4. Check the gap after the last element.
5. Return all missing ranges in ascending order.

Invariant:
Each appended range contains only missing integers.
All gaps before the current position have been handled.
"""

# Intuition
"""
The input is sorted and contains distinct values.

Every missing range must occur in one of three places:
- Before the first element.
- Between two consecutive elements.
- After the last element.

For adjacent existing values a and b,
the missing interval is [a + 1, b - 1],
provided that b - a > 1.
"""

# Time
"""
O(n): Each adjacent pair is checked once.
"""

# Space
"""
O(1) auxiliary space, excluding the output.

The output may contain O(n) missing ranges.
"""

# Conclusion
"""
Use the existing numbers as boundaries to identify gaps.

Remember:
Beginning gap: [lower, nums[0] - 1]
Middle gap:    [nums[i] + 1, nums[i + 1] - 1]
Ending gap:    [nums[-1] + 1, upper]
"""