import math 
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # The O(1) solution make use of the output array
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
        




    def productExceptSelfExtraSpace(self, nums: List[int]) -> List[int]:
        n = len(nums)
        total = math.prod(nums)
        preProduct = [1] * (n + 1)
        sufProduct = [1] * (n + 1)

        # [1, 2, 4, 6] -> [1, 2, 8, 24]
        # [-1, 0, 1, 2, 3] -> [-1, 0, 0, 0, 0]
        for i in range(n):
            preProduct[i] = nums[i] * preProduct[i - 1]
        
        # [1, 2, 4, 6] -> [48, 48, 24, 6]
        # [-1, 0, 1, 2, 3] -> [0, 0, 6, 6, 3]
        for i in reversed(range(n)):
            sufProduct[i] = nums[i] * sufProduct[i + 1]
        
        output = []
        for i in range(n):
            leftProduct = preProduct[i - 1]
            # i  <= n - 2 
            rightProduct = sufProduct[i + 1]
            output.append(leftProduct * rightProduct)

        return output