class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        rows, cols = len(mat), len(mat[0])
        diagonals = [[] for _ in range(rows + cols + 1)]

        for row in range(rows):
            for col in range(cols):
                diagonals[row + col].append(mat[rows - 1 - row][col])

        for diag in diagonals:
            diag.sort()

        for indx, diag in enumerate(diagonals):
            d = rows - 1 - indx
            row = max(0, d)
            col = max(0, -d)

            for val in diag:
                mat[row][col] = val
                row += 1
                col += 1
        return mat
