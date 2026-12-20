class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n
        left, right = 0, n-1

        for indx in range(n-1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                result[indx] = nums[left] * nums[left]
                left += 1
            else:
                result[indx] = nums[right] * nums[right]
                right -= 1

        return result
