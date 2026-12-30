class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsum = nums[0]
        cursum = 0
        for i in range(len(nums)):
            if cursum < 0:
                cursum = 0
            cursum += nums[i]
            if cursum > maxsum:
                maxsum = cursum
        return maxsum
        