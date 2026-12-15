class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #Using hashmap
        '''
        d = collections.defaultdict()
        for idx, num in enumerate(numbers):
            d[num] = idx
        '''
        d = {}
        for idx, num in enumerate(numbers):
            complement = target - num
            if complement in d:
                return [d[complement] + 1, idx + 1]
            d[num] = idx




                

        