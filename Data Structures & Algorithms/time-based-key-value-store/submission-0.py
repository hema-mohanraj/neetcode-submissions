from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.store = {}        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.store:
            self.store[key] = []
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        values_list = self.store.get(key, [])
        res = ""

        if values_list == []:
            return res
        
        #binary search begins
        l, r = 0, len(values_list) - 1
        while l <= r:
            m = l + (r - l) // 2
            if values_list[m][1] == timestamp:
                res = values_list[m][0]
                return res
            elif values_list[m][1] < timestamp:
                res = values_list[m][0]
                l = m + 1
            else:
                r = m - 1
        return res
        
