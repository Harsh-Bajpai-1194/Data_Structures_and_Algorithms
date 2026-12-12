class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        prod=1
        for i in range(len(nums)):
            nums[i]=abs(nums[i])
        minimum=min(nums)
        i=nums.index(minimum)
        nums[i]=10**5
        nums.sort(reverse=True)
        return nums[0]*nums[1]*nums[2]