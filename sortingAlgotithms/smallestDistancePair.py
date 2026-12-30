class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()
        low, high = 0, nums[-1] - nums[0]

        while low < high:
            mid = (low + high) // 2
            left, total = 0, 0

            for right in range(len(nums)):
                while nums[right] - nums[left] > mid:
                    left += 1
                total += right - left

            if total >= k:
                high = mid
            else:
                low = mid + 1
        return low


# test cases:
nums = [1, 6, 1]
k = 3
s = Solution()
print(s.smallestDistancePair(nums, k))
