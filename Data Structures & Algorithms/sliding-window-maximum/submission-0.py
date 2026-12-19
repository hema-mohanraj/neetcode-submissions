class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        l = r = 0
        output = []
        #approach : monotonic decreasing queue

        while r < len(nums):
            #pop smaller values from the right (if already_present_num_in_queue < current_num, deque the smaller num)
            while q and nums[q[-1]] < nums[r]:
                q.pop() #pop right (like a stack)
            q.append(r)

            #pop values from the left
            if l > q[0]:
                q.popleft()

            #append the first value of q (max value) into output array
            #append l only when the window size is reached
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1
            
            r += 1

        return output


