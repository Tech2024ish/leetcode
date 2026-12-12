class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        heights = [0] * cols
        best = 0

        for row in range(rows):
            for col in range(cols):
                heights[col] = heights[col] + \
                    1 if matrix[row][col] == "1" else 0

            for col in range(cols):
                height = heights[col]
                if height == 0:
                    continue
                left = right = col

                while left - 1 > + 0 and heights[left - 1] >= height:
                    left -= 1

                while right + 1 < cols and heights[right + 1] >= height:
                    right += 1

                width = right - left + 1
                best = max(best, width * height)
        return best
