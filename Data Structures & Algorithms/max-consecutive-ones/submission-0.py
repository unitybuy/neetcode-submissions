class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cur = 0
        pre = 0
        for i in range(0, len(nums)):
            if nums[i] == 1:
                cur += 1
            else:
                if pre <= cur:
                    pre = cur
                cur = 0
        return pre if pre>cur else cur