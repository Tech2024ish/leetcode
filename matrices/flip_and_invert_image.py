class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        for row in image:
            left, right = 0, len(row) - 1

            while left < right:
                row[left], row[right] = row[right], row[left]
                left += 1
                right -= 1

            for i in range(len(row)):
                row[i] = 1 if row[i] == 0 else 0
        return image
