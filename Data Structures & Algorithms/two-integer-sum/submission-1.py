class Solution:
# Time: O(n) at worst
# Space: O(n) at worst
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seen:
                return[seen[complement], i]
            seen[nums[i]] = i
        
        return []