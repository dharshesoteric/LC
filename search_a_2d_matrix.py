class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        l1, r1 = 0, len(matrix) - 1

        while l1 <= r1:

            mid = (l1 + r1) // 2

            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                l2, r2 = 0, len(matrix[mid]) - 1

                while l2 <= r2:

                    middle = (l2 + r2) // 2

                    if matrix[mid][middle] == target:
                        return True

                    elif matrix[mid][middle] > target:
                        r2 = middle - 1

                    else:
                        l2 = middle + 1
                        
                return False
                
            elif target < matrix[mid][0] and target < matrix[mid][-1]:
                r1 = mid - 1
            else:
                l1 = mid + 1
        
        return Falsee