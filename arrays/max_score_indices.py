class Solution:
    def maxScoreIndices(self, nums: list[int]) -> list[int]:
        # at i=0: nums left is empty, thus we count one's
        score = nums.count(1)
        best = score
        result = [0]

        for i, num in enumerate(nums):
            score += 1 if num == 0 else -1
            if score > best:
                best = score
                result = [i+1]
            elif score == best:
                result.append(i+1)
        return result
