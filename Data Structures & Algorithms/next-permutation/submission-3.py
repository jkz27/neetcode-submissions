class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums) == 1: return

        # 1. Find pivot
        pivot = -1

        for i in range(len(nums) - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                pivot = i
                break
        
        if pivot != -1: 
            # 2. Find right most successor
            right_most_successor = float('inf')
            right_most_successor_index = 0
            
            for i in range(len(nums) - 1, pivot, -1):
                if nums[i] < right_most_successor and nums[i] > nums[pivot]:
                    right_most_successor = nums[i]
                    right_most_successor_index = i

            nums[right_most_successor_index], nums[pivot] = nums[pivot], nums[right_most_successor_index]    

        # 3. Sort the right order
        l,r = pivot + 1, len(nums) - 1

        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
            

        