class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        nums_idx = [(num, idx) for idx, num in enumerate(nums)]

        nums_idx.sort()
        left = 0
        right = len(nums)-1

        while left < right:
            summ = nums_idx[left][0] + nums_idx[right][0]  
            if summ == target:
                return sorted([nums_idx[left][1], nums_idx[right][1]])
            elif summ > target:
                right -= 1
            else:
                left += 1   
        
            

        
        