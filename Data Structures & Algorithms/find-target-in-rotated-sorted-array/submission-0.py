class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n - 1
        first = l

        #first finding the index 0 element
        while l <= r:
            m = l + (r - l) // 2
            
            if nums[m] < nums[first]:
                first = m

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m - 1
        
        #original_idx = (current_idx - shift) + n (if c_idx - shift is negative). Or else original_idx = (c_idx - shift)
        shift = first
        L, R = 0, n-1
        
        while L <= R:
            m = (L + R) // 2
            correct_m = (m + shift) % n

            if target == nums[correct_m]:
                return correct_m
            elif target > nums[correct_m]:
                L = m + 1
            else:
                R = m - 1
        return -1






        