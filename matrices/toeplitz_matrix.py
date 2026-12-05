class Solution:
    def isToeplitzMatrix(self, matrix: list[list[int]]) -> bool:
        for row in range(1, len(matrix)):
            for col in range(1, len(matrix[0])):
                if matrix[row][col] != matrix[row - 1][col - 1]:
                    return False
        return True


# test cases
sol = Solution()
matrix1 = [[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]
print(sol.isToeplitzMatrix(matrix1))

matrix = [[1, 2], [2, 2]]
print(sol.isToeplitzMatrix(matrix))
