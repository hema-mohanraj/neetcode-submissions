class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        #for each elem in the nums array, we implement the 2-sum approach which we used in sorted arrays - where we used left and right ptrs to keep track of the sum - it's easy
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                threesum = nums[i] + nums[left] + nums[right]
                if threesum > 0:
                    right -= 1
                elif threesum < 0:
                    left += 1
                else: #threesum == 0
                    res.append([nums[i], nums[left], nums[right]])
                    left , right = left + 1, right - 1
                    #eg: [-2,-2,0,0,2,2] -> say left is pointing at leftmost elem and right is pointing at rightmomst elem. now, after finding the solution at (-2,2), we check whether ther next elem is also the same, if so, we keep on iterating left or right or both until the next elem is unique or not the same - as follows - bcoz, we don't want any repetition of the same results
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                    #We can even skip the below loop because the rest of the above codes will take care of the right ptrs if in case of duplicates
                    '''
                    while nums[right] == nums[right + 1] and left<right:
                        right -= 1
                    '''

        return res
        