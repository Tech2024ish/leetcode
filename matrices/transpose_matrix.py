class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        rows = len(matrix)
        cols = len(matrix[0])

        transMat = [[0 for j in range(rows)] for i in range(cols)]
        for col in range(cols):
            for row in range(rows):
                transMat[col][row] = matrix[row][col]
        return transMat
