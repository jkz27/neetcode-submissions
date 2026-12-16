class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        # 1. If the array is empty, entire [lower, upper] is a gap
        if len(nums) == 0: return [[lower, upper]]
        
        missing_ranges = []
        
        # 2. Is there a gap between lower and first number
        if lower < nums[0]:
            missing_ranges.append([lower, nums[0] - 1])
        
        # 3. Finding gap in the middle
        for i in range(len(nums) - 1):
            if nums[i + 1] - nums[i] > 1:
                missing_ranges.append([nums[i] + 1, nums[i + 1] - 1])
    
        # 4. Find is there gap between last number and upper
        if upper> nums[len(nums) - 1]:
            missing_ranges.append([nums[len(nums) - 1] + 1, upper])
        
        
        return missing_ranges
        