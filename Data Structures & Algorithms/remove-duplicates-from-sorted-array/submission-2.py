class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i,j = 0,1
        while j < len(nums):
            if not nums[i] == nums[j]:
                i +=1
                nums[i] = nums[j]
            j +=1
        return len(nums[:i+1])