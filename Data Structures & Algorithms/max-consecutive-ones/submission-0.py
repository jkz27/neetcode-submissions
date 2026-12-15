class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        longest = 0
        output = 0
        for num in nums:
            longest = 0 if num == 0 else (longest + 1)
            output = max(output, longest)

        return output
            
        