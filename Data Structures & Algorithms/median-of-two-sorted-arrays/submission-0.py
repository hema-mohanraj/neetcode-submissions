class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        # Always binary search the smaller array
        if len(A) > len(B):
            A, B = B, A

        m, n = len(A), len(B)
        total = m + n
        half = (total + 1) // 2  # Left partition size (holds extra element if total is odd)

        l, r = 0, m
        while l <= r:
            i = (l + r) // 2  # Elements taken from A
            j = half - i      # Elements taken from B

            A_left = A[i - 1] if i > 0 else float("-inf")
            A_right = A[i] if i < m else float("inf")
            B_left = B[j - 1] if j > 0 else float("-inf")
            B_right = B[j] if j < n else float("inf")

            # Check if partition is valid
            if A_left <= B_right and B_left <= A_right:
                if total % 2 == 1:
                    return float(max(A_left, B_left))
                return (max(A_left, B_left) + min(A_right, B_right)) / 2.0
            elif A_left > B_right:
                # Too many elements from A; shift cut left
                r = i - 1
            else:
                # Too few elements from A; shift cut right
                l = i + 1
