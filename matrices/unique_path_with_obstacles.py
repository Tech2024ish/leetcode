class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])

        for r in range(m):
            for c in range(n):

                if obstacleGrid[r][c] == 1:  # diable to pass on cell with obstacle
                    obstacleGrid[r][c] = 0

                elif r == 0 and c == 0:
                    obstacleGrid[r][c] = 1

                else:
                    top = obstacleGrid[r - 1][c] if r > 0 else 0
                    left = obstacleGrid[r][c - 1] if c > 0 else 0
                    obstacleGrid[r][c] = top + left

        return obstacleGrid[m - 1][n - 1]
