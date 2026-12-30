class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        unique_sum = sum(set(nums))
        duplicate = sum(nums) - unique_sum
        missing = n * (n + 1) // 2 - unique_sum

        return [duplicate, missing]


nums = [1, 2, 2, 4]
s = Solution()
print(s.findErrorNums(nums))

# test case 2
nums2 = [1, 1]
print(s.findErrorNums(nums2))
