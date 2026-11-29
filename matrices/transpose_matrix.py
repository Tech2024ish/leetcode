from typing import List


class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        rows = len(matrix)
        cols = len(matrix[0])

        transMat = [[0 for j in range(rows)] for i in range(cols)]
        for col in range(cols):
            for row in range(rows):
                transMat[col][row] = matrix[row][col]
        return transMat


matrix = [[1, 2, 3], [4, 5, 6]]
sol = Solution()
print(sol.transpose(matrix))
