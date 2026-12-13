class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        l = len(nums)
        pre = [1] * l
        post = [1] * l
        res = []
        
        for i in range(l):
            if i == 0:
                pre[i] = 1
                post[l-i-1] = 1
            else:
                pre[i] = pre[i-1] * nums[i-1]
                post[l-i-1] = post[l-i] * nums[l-i]
        
        for i in range(l):
            res.append(pre[i] * post[i])
        
        return res
        