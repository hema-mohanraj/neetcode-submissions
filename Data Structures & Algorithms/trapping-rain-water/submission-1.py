class Solution:
    def trap(self, height: List[int]) -> int:
        #without using excess storage. Solving in O(1) space and O(n) time complexities
        n = len(height)
        l, r = 0, n-1
        #maxl -> max from left of the array
        #maxr -> max from right of the array
        maxl, maxr = height[l], height[r]
        res = 0

        while l < r:
            if maxl < maxr: #So, no need to check min(maxl, maxr)
                l += 1
                maxl = max(maxl, height[l]) #this line eliminates that the possibility that the next line ending up producing -ve value
                res += maxl - height[l] 
            
            else:
                r -= 1
                maxr = max(maxr, height[r])
                res += maxr - height[r]
        return res

        
        