class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        countSet = set()
        max_length, c_length = 0, 0
        l, r = 0, 0

        for elem in s:
            if elem not in countSet:
                countSet.add(elem)
                c_length += 1
                r += 1
            else:
                while s[l] != elem:
                    countSet.remove(s[l])
                    c_length -= 1
                    l += 1
                l += 1
            max_length = max(max_length, c_length)
        return max_length

        