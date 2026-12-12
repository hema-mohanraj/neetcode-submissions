class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        d = {}
        
        for x in nums:
            d[x] = d.get(x, 0) + 1
        
        ls = []
        for key, val in d.items():
            ls.append((key, val))
        
        ls.sort(key = lambda x: x[1], reverse = True)

        final = []
        for i in range(k):
            final.append(ls[i][0])
        
        return final


        














        