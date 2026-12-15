class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        #brute force
        res = 0
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                area = (j-i) * min(heights[i], heights[j])
                res = max(res, area) 
        return res
        '''
        left, right = 0, len(heights) - 1
        res = 0
        while left < right:
            area = (right - left) * min(heights[left], heights[right])
            res = max(res, area)
            if heights[left] < heights[right]:
                pre_l = heights[left]
                left += 1
                #motivated from 3sum - 2 ptr approach
                while left<right and heights[left] < pre_l:
                    left += 1
            else:
                pre_r = heights[right]
                right -= 1
                #motivated from 3sum - 2 ptr approach
                while left<right and heights[right] < pre_r:
                    right -= 1
        return res

        