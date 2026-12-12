class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26  # Frequency array for 'a' through 'z'
            for c in s:
                count[ord(c) - ord('a')] += 1
            key = tuple(count)
            '''
            if key not in res:
                res[key] = []
            '''
            res[key].append(s)
        return list(res.values())
















        