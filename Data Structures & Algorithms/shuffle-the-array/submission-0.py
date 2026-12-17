class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        first, second, output = nums[:n], nums[n:], []

        for i in range(n):
            output.append(first[i])
            output.append(second[i])
        
        return output


# Time: O(n)
# Space: O(n)


        
