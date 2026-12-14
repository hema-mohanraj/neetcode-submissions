class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        l = len(nums)
        res = [1] * l
        
        for i in range(l):
            if i == 0:
                continue
            res[i] = nums[i-1] * res[i-1]

        post = 1
        for i in range(l-1, -1, -1):
            if i == l-1:
                continue
            post *= nums[i+1]
            res[i] *= post
        
        return res
        