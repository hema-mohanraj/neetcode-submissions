class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        maxl = [0]*n
        maxr = [0]*n
        res = [0]*n
        maxil, maxir, fill = 0, 0, 0
        #creating max array from left side
        for i in range(n):
            if i:
                maxil = max(maxil, height[i-1])
                maxl[i] = maxil
        #creating max array from right side
        for i in range(n-2, -1, -1):
            maxir = max(maxir, height[i+1])
            maxr[i] = maxir
        #at each index of result => min(maxl[i], maxr[i]) - height[i]
        # if it is negative, put 0. If +ve, add them up in the fill ans
        for i in range(n):
            tmp = min(maxl[i], maxr[i]) - height[i]
            if tmp <= 0:
                res[i] = 0
            else:
                res[i] = tmp
            fill += res[i]
        return fill
        
        