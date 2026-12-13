class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows, cols = len(mat), len(mat[0])
        BIG = rows + cols

        for r in range(rows):
            for c in range(cols):

                if mat[r][c] == 0:
                    continue
                mat[r][c] = BIG

                if r > 0:
                    mat[r][c] = min(mat[r][c], mat[r - 1][c] + 1)

                if c > 0:
                    mat[r][c] = min(mat[r][c], mat[r][c - 1] + 1)

        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                if r < rows - 1:
                    mat[r][c] = min(mat[r][c], mat[r + 1][c] + 1)
                if c < cols - 1:
                    mat[r][c] = min(mat[r][c], mat[r][c + 1] + 1)
        return mat
