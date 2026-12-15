class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        l = 0
        r = m - 1
        while l <= r:
            mid = (l + r + 1) // 2
            if target >= matrix[mid][0] and target <= matrix[mid][n - 1]:
                break
            elif target > matrix[mid][-1]:
                l = mid + 1
            else:
                r = mid - 1
        if l > r:
            return False
        row = (l + r + 1) // 2
        l,r = 0 ,n - 1
        while l <= r:
            mid = (l + r + 1) //2
            if target > matrix[row][mid]:
                l = mid + 1
            elif target < matrix[row][mid]:
                r = mid - 1
            else:
                return True
        
        return False
            

        