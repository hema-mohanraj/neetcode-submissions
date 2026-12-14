class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        l = len(nums)
        res = [1] * l
        
        for i in range(1,l):
            res[i] = nums[i-1] * res[i-1]

        post = 1
        for i in range(l-1, -1, -1):
            res[i] *= post
            post *= nums[i]
        
        return res
        