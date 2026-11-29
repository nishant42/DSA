class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total= sum(nums)
        left=0
        right=0
        result= -1

        for i,j in enumerate(nums):
            right=total-left-j
            if right==left:
                return i
            left+=j
        return result