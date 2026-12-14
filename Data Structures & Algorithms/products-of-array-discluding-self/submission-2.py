class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        preProduct = 1
        for i in range(len(nums)):
            res[i] = preProduct
            preProduct *= nums[i]

        postProduct = 1
        for i in reversed(range(len(nums))):
            res[i] *= postProduct
            postProduct *= nums[i]

        return res


# Intuition
"""
For each index i:
res[i] = product of elements LEFT of i
       * product of elements RIGHT of i.

Use the output array to store Prefix Products,
then multiply by Suffix Products.

No division needed, so zeros are handled correctly.
"""


# Approach: Running Prefix + Suffix Products (Optimal)
# Algo
"""
1. Initialize res = [1] * n.

2. Left-to-right:
   res[i] = preProduct
   preProduct *= nums[i]

3. Right-to-left:
   res[i] *= postProduct
   postProduct *= nums[i]

4. Return res.

Invariant:
- preProduct contains the product BEFORE index i.
- postProduct contains the product AFTER index i.

Index Rules:
- Forward: range(n) -> 0 to n-1.
- Backward: reversed(range(n)) -> n-1 to 0.
- No i-1 or i+1 indexing needed.

Important:
Update running products AFTER using them.
This ensures nums[i] is excluded from its own product.
"""


# Time
"""
O(n) - Two linear passes.
"""


# Space
"""
O(1) - Auxiliary space (two running products).
O(n) - Output array (not counted as auxiliary space).
"""