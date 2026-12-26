class Solution:

    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = {}

        for i, num in enumerate(nums):
            # prev seen[num] is smaller than curr i
            # so lets make seen[num] j
            # so i - seen[num] guaranteed to be positive
            if num in seen and i - seen[num] <= k:
                return True
            seen[num] = i
        
        return False 


        