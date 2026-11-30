from typing import List


class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        rows, cols = len(mat), len(mat[0])
        diagonals = [[] for _ in range(rows+cols-1)]

        for row in range(rows):
            for col in range(cols):
                diagonals[row+col].append(mat[row][col])

        result = []
        for i in range(len(diagonals)):
            if i % 2 == 1:
                result.extend(diagonals[i])
            else:
                result.extend(reversed(diagonals[i]))
        return result


sol = Solution()
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(sol.findDiagonalOrder(mat))
