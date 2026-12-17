class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        base = 1001

        # 1. Encode arithmatic packing
        # Encoded = original + newValue * base
        # original = Encoded % (newValue * base)
        # newValue = Encoded // base Because it rounds down so there will only be newValue number of base since original < base
        for i in range(n):
            nums[i] = nums[i] + nums[i + n] * base
        
        print(nums)
        
        # 2. Unpack from right to left avoid number being overwritten
        # If we unpacked from left to right, the y number will overwrite the second spot which stores xy for the next pair

        j = 2 * n - 1
        for i in range(n - 1, -1, -1):
            x = nums[i] % base
            y = nums[i] // base
            nums[j] = y
            nums[j - 1] = x
            j -= 2

        return nums

        

# Time: O(n)
# Space: O(n)

