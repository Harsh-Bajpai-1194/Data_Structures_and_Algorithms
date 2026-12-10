class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dict = {j:i for i,j in enumerate(nums)}
        for i,j in operations:
            index=dict.pop(i)
            nums[index]=j
            dict[j]=index
        return nums