class Solution:
    def maxSum(self, nums1: list[int], numss2: list[int]) -> int:
        MOD = (10 ** 9) + 7
        sum1 = sum2 = total = 0
        left = right = 0

        while left < len(nums1) and right < len(numss2):
            if nums1[left] < numss2[right]:
                sum1 += nums1[left]
                left += 1

            elif nums1[left] > numss2[right]:
                sum2 += numss2[right]
                right += 1

            else:
                total += max(sum1, sum2) + nums1[left]
                sum1 = sum2 = 0
                left += 1
                right += 1

        sum1 += sum(nums1[left:])
        sum2 += sum(numss2[right:])
        total += max(sum1, sum2)

        return total % MOD
