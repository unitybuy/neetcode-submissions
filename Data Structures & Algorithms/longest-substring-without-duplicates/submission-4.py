class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        charSet = set()
        length = float("-inf")
        for R in range(0, len(s)):
            while s[R] in charSet:
                charSet.remove(s[L])
                L += 1
            charSet.add(s[R])
            length = max(length, R-L+1)
        return 0 if length == float("-inf") else length