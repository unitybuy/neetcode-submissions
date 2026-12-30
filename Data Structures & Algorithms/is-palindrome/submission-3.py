class Solution:
    def isPalindrome(self, s: str) -> bool:
        L,R = 0, len(s)-1
        while L < R:
            if not s[R].isalnum() or s[R] == " ":
                R -= 1
                continue
            if not s[L].isalnum() or s[L] == " ":
                L+=1
                continue
            if L < R and s[L].lower() != s[R].lower():
                return False
            L += 1
            R -= 1
        return True
