class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        row, cols = len(matrix), len(matrix[0])
        left, right = 0, row*cols-1
        while left <= right:
            mid = left+(right-left)//2
            val = matrix[mid//cols][mid%cols]
            if val == target:
                return True
            elif val < target:
                left = mid+1
            else:
                right = mid-1
        return False

        