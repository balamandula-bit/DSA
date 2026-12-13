class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        m = ""
        n = ""

        for ch in s:
            if ch == "#":
                m = m[:-1]
            else:
                m = m + ch
        
        for ch in t:
            if ch == "#":
                n = n[:-1]
            else:
                n = n + ch

        return m == n

        # if len(m) != len(n):
        #     return False
        
        # for ch in range(len(m)):
        #     if m[ch] != n[ch]:
        #         return False
            
        
        # return True

        