class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix) - 1
        
        while top <= bottom:
            mid = (top + bottom) // 2
            if target < matrix[mid][0]:
                bottom = mid - 1
            
            elif target > matrix[mid][-1]:
                top = mid + 1
            
            else:
                left = 0
                right = len(matrix[0]) - 1
                while left <= right:
                    center = (left + right) // 2

                    if target < matrix[mid][center]:
                        right = center - 1
                    
                    elif target > matrix[mid][center]:
                        left = center + 1
                    
                    else:
                        return True

                return False
        return False

        



        