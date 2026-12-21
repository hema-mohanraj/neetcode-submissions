from collections import defaultdict

class TimeMap:

    def __init__(self):
        # Maps key -> list of (timestamp, value) pairs
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.store[key]
        res = ""
        l, r = 0, len(values) - 1

        # Binary search for the rightmost timestamp <= target timestamp
        while l <= r:
            m = l + (r - l) // 2
            if values[m][0] <= timestamp:
                res = values[m][1]  # Valid candidate; record and search right for a closer one
                l = m + 1
            else:
                r = m - 1

        return res
