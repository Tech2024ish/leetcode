class Solution:
    def minLengthAfterRemovals(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        n = len(nums)
        maxNum = max(count.values())
        return max(2 * maxNum - n, n % 2)
