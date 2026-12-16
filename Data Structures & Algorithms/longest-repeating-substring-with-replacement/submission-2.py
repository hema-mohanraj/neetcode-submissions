class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) <= 1: return len(s)
        l, r = 0, 0
        d = {}
        res = 0

        for r in range(len(s)):
            d[s[r]] = d.get(s[r], 0) + 1
        
            while (r-l+1) - max(d.values()) > k:
                d[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res
        