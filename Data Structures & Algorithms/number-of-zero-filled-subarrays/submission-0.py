class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        output = count = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                count += 1
                output += count
            else:
                count = 0

        return output
        