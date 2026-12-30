class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()

        def countPairs(distance: int) -> int:
            total = 0
            left = 0

            for right in range(len(nums)):
                if nums[right] - nums[left] > distance:
                    left += 1
                total += right - left
            return total

        low, high = 0, nums[-1] - nums[0]
        while low < high:
            mid = (low + high) // 2

            if countPairs(mid) >= k:
                high = mid
            else:
                low = mid + 1
        return low


# test cases
nums = [1, 6, 1]
k = 3
s = Solution()
print(s.smallestDistancePair(nums, k))
