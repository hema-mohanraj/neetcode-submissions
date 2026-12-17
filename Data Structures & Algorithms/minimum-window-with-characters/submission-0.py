class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""
        
        d1 = collections.defaultdict(int)
        d2 = collections.defaultdict(int)

        for i in range(len(t)):
            d1[t[i]] += 1
            d2[t[i]] = 0
        have, seen = len(t), 0
        mini = float("inf")
        mini_string = ""

        
        l, r = 0, 0
        while r < len(s) or seen == have:
            if seen == have:
                while s[l] not in d2:
                    l += 1
                    
                if r-l < mini: 
                    mini = min(mini, len(s[l:r]))
                    mini_string = s[l:r] 
                
                if s[l] in d2:
                    d2[s[l]] -= 1
                    if d2[s[l]] < d1[s[l]]:
                        seen -= 1
                l += 1  

            elif seen < have:
                if s[r] in d2:
                    d2[s[r]] += 1
                    if d2[s[r]] <= d1[s[r]]:
                        seen += 1
                r += 1
        
        
        return mini_string
        
