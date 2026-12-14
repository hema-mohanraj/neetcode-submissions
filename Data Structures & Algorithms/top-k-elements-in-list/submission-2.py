class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Initializing 'd' dictionary to store the frequencies
        d = {}
        n = len(nums)

        #Storing the values and the corresponding frequencies in the 'd' dictionary
        for x in nums:
            d[x] = d.get(x,0) + 1
        
        # Our heap
        h = []
        for key, val in d.items():
            heapq.heappush(h, (val, key)) #Pushing (frequency, key) pairs into the Min-heap, where the tuples are stored based on the frequencies called 'val'
            if len(h) > k:
                heapq.heappop(h)

        #Our final result array
        res = []
        for x in h:
            res. append(x[1])

        return res





        














        