class Solution:
    def findLengthOfShortestSubarray(self, arr: list[int]) -> int:
        n = len(arr)
        left = 0
        while left + 1 < n and arr[left] <= arr[left + 1]:
            left += 1

        right = n - 1
        while right - 1 and arr[right - 1] <= arr[right]:
            right -= 1

        best = min(n - left - 1, right)
        j = right

        for i in range(left + 1):
            while j < n and arr[j] < arr[i]:
                j += 1
            if j == n:
                break
            best = min(best, j - i - 1)
        return best
