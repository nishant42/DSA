class NumArray:

    def __init__(self, nums: list[int]):
        self.running=[]
        x=0
        for i,j in enumerate(nums):
            x+=j
            self.running.append(x)

    def sumRange(self, left: int, right: int) -> int:
        if left==0:
            return self.running[right]
        else:
            return self.running[right]-self.running[left-1]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)