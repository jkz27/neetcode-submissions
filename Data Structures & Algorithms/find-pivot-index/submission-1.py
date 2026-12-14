class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums)
        # to include the 0 on the left
        prefixSum = [0] * (n + 1)


        # [0, 1, 8, 11, 17, 22, 28]
        for i in range(n):
            prefixSum[i + 1] = prefixSum[i] + nums[i]
        

        for i in range(n):
            # Since we padded prefixSum[0:n] = leftSum
            leftSum = prefixSum[i]
            rightSum = prefixSum[n] - prefixSum[i] - nums[i]
            if leftSum == rightSum:
                return i

        return -1
        