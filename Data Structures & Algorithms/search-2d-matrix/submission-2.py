class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # initiation
        left = 0
        m = len(matrix)
        n = len(matrix[0])
        right = (m * n) -1

        # iteration
        while left <= right:
            middle = (left + right) // 2
            middle_m_index = middle // n
            middle_n_index = middle % n
            print(left, middle, right, "||", middle_m_index, middle_n_index)

            if matrix[middle_m_index][middle_n_index] == target:
                return True
            elif matrix[middle_m_index][middle_n_index] > target:
                right = middle - 1
            else:
                left = middle + 1
            
        return False

        