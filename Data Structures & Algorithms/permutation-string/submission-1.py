class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        d1, d2 = {}, {}
        length = len(s1)
        matches = 0
        for i in range(26):
            d1[chr(97+i)], d2[chr(97+i)] = 0, 0

        for i in range(length):
            d1[s1[i]] += 1
            d2[s2[i]] += 1   
        
        #finding matches
        for i in range(26):
            if d1[chr(97+i)] == d2[chr(97+i)]:
                matches += 1

        
        l, r = 0, length - 1
        while r < len(s2):
            if matches == 26:
                return True

            d2[s2[l]] -= 1
            if d2[s2[l]] == d1[s2[l]]:
                matches += 1
            elif d2[s2[l]] + 1 == d1[s2[l]]:
                matches -= 1
            
            l, r = l+1, r+1

            if r < len(s2):
                d2[s2[r]] += 1

                if d2[s2[r]] == d1[s2[r]]:
                    matches += 1
                elif d2[s2[r]] - 1 == d1[s2[r]]:
                    matches -= 1

        return False
            
        
        