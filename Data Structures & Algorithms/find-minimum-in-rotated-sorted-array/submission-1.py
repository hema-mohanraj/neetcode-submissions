class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[l] #in the already sorted array, most likely the smalled element is gonna be in the left most position of the array if in case if the array is not rotated.

        while l <= r:
            m = l + (r - l) // 2
            res = min(res, nums[m])

            if nums[m] > nums[r]:
                #search right
                l = m + 1
                
            else:
                #search left
                r = m - 1
        
        return res



        