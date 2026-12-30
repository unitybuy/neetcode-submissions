class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        length = float("-inf")
        if len(s) == 1 :
            return 1
        for R in range(1, len(s)):
            if s[R] not in s[L:R]:
                length = max(length, R-L+1)
            else:
                while L < R:
                    L +=1
                    if s[R] not in s[L:R]:
                        length = max(length, R-L +1)
                        break
        return 0 if length == float("-inf") else length