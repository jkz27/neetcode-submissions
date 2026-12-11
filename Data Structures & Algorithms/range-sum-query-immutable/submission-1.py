class NumArray:

    def __init__(self, nums: List[int]):
        total = 0
        self.prefixSum = []
        for num in nums:
            total += num
            self.prefixSum.append(total)

    def sumRange(self, left: int, right: int) -> int:
        preLeft = self.prefixSum[left - 1] if left > 0 else 0
        preRight = self.prefixSum[right]
        return preRight - preLeft


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)

# Attempt 1 — Original Thought Process
# Intuition
"""
Typical Presum algo
"""

# Approach: Array + Presum
# Algo
"""

"""

# Time
"""
O(n) for init
O(1) for sumRange
"""

# Space
"""
O(n) for presum array
"""