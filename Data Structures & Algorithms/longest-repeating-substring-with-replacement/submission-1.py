class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) <= 1: return len(s)
        l, r = 0, 0
        d = {}
        res = 0

        for r in range(len(s)):
            d[s[r]] = d.get(s[r], 0) + 1
            c_len = r-l+1
            max_freq = max(d.values())
            if c_len - max_freq <= k:
                res = max(res, c_len)
            else:
                d[s[l]] -= 1
                l += 1
        return res
        