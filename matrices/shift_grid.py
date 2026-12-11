class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list]:
        rows, cols = len(grid), len(grid[0])
        result = [[0] * cols for _ in range(rows)]
        total = rows * cols

        for row in range(rows):
            for col in range(cols):
                cell = (row * cols + col + k) % total
                result[cell // cols][cell % cols] = grid[row][col]
        return result
