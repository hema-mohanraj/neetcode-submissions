class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        d1 = {}
        d2 = {}
        for key1 in s:
            d1[key1] = d1.get(key1, 0) + 1
        for key2 in t:
            d2[key2] = d2.get(key2, 0) + 1
        if d1 == d2:
            return True
        return False
        '''

        d1 = {x: s.count(x) for x in set(s)}
        d2 = {x: t.count(x) for x in set(t)}
        
        if d1 == d2:
            return True
        return False
