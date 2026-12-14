class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #Creating the set of the input nums list to access each element - since accessing requires only O(1) time in sets
        numSet = set(nums)
        longest = 0

        for num in nums:
            elem = num
            #Checking whether the current element is the start of the sequence. If not, we continue. Else, we proceed with finding the length of that sequence by iterating with +1 continuously until the elem is not present in the numSet.
            if (elem - 1) in numSet:
                continue
            
            #Finding the length of each sequence
            seq_length = 0
            while (elem in numSet):
                seq_length += 1
                elem += 1
            
            #Updating the 'longest' count.
            longest = max(seq_length, longest)

        return longest



        