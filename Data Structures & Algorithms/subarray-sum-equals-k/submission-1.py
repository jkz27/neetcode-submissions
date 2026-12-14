class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        prefix_count = {0 : 1}
        prefix = 0

        for i in range(len(nums)):
            prefix += nums[i]
            target = prefix - k
            res += prefix_count.get(target, 0)
            prefix_count[prefix] = prefix_count.get(prefix, 0) + 1
        
        return res

            
        