class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2 = ""
        for char in s:
            if char.isalnum():
                s2 += char.lower()
        f, l = 0, len(s2)-1
        while f<l:
            if s2[f] != s2[l]:
                return False
            f += 1
            l -= 1
        return True
        