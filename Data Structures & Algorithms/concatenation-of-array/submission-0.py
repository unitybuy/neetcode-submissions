class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums)
        new = [0] * 2 * length
        for i in range(2*length):
            if i >= length:
                new[i] = nums[i-length]
                continue
            new[i] = nums[i]
        return new