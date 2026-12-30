class Solution:
    def isValid(self, s: str) -> bool:
        p = []
        for b in s:
            if b in ["(","[","{"]:
                p.append(b)
            else:
                if b in [")", "}", "]"] and p == []:
                    return False
                elif b == "]" and p[-1] != "[":
                    return False
                elif b == "}" and p[-1] != "{":
                    return False
                elif b == ")" and p[-1] != "(":
                    return False
                else:
                    p.pop()
        return p == []

        