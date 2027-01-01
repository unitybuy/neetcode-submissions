class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        cursum, Sum, curmin, maxsum, minsum = 0,0,0,float("-inf"),float("inf")
        for num in nums:
            cursum = max(cursum + num, num)
            curmin = min(curmin + num, num)
            Sum += num
            maxsum = max(maxsum, cursum)
            minsum = min(minsum, curmin)
        return max(maxsum, Sum - minsum) if maxsum > 0 else maxsum