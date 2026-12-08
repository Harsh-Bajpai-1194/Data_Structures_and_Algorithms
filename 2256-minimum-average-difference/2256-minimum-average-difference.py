class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        a = sum(nums)
        b = 0
        min_diff = float('inf')
        c = 0
        for i in range(n):
            b += nums[i]
            a -= nums[i]
            left_avg = b // (i + 1)
            right_avg = 0 if i == n - 1 else a // (n - 1 - i)
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                c = i
        return c