class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''
        #Brute force worst case: time & space complexities: O(n^2), O(1)
        n = len(numbers)
        for i in range(n):
            for j in range(i+1, n):
                if numbers[i] + numbers[j] == target:
                    return [i+1, j+1]
        '''
        #Using Binary search approach:
        #Time & Space complexities: O(nlogn), O(1)
        for i in range(len(numbers)):
            complement = target - numbers[i]
            #Now, we search for the complement in the rest of the array as follows from the index i+1 to the last index of the array
            #Binary search of a num takes O(logn).But when repeated for each and every element in the array, it takes O(nlogn)
            left = i + 1
            right = len(numbers) - 1
            while left <= right:
                #mid = (left + right) // 2
                mid = left + (right - left) // 2

                if complement == numbers[mid]:
                    return [i + 1, mid + 1]
                elif complement > numbers[mid]:
                    left = mid + 1
                else:
                    right = mid - 1



                

        