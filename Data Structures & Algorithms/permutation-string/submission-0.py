class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        d1, d2 = {}, {}
        length = len(s1)
        for i in range(26):
            d1[chr(97+i)] = 0
            d2[chr(97+i)] = 0

        for i in range(length):
            d1[s1[i]] += 1
            d2[s2[i]] += 1            
        
        l, r = 0, length - 1
        while r < len(s2):
            if d1 == d2:
                return True

            d2[s2[l]] -= 1
            
            l, r = l+1, r+1
            if r < len(s2):
                d2[s2[r]] += 1

        return False
            
        
        