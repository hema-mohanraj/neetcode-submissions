class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #1D indexing
        rows = len(matrix)
        cols = len(matrix[0])
        n = rows * cols
        arr = [0] * n
        for r in range(rows):
            for c in range(cols):
                idx = r * cols + c
                arr[idx] = matrix[r][c]
        
        #binary search
        l, r = 0, n-1

        while l <= r:
            mid = l + (r - l) // 2
            if arr[mid] == target:
                return True
            elif target > arr[mid]:
                l = mid + 1
            else:
                r -= 1
        return False

        