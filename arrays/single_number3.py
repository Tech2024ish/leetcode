class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0
        for num in nums:
            xor ^= num

        # -xor calculated by 2's complement of xor
        diff = xor & -xor
        a = 0
        for num in nums:
            if num & diff:
                a ^= num
        return [a, xor ^ a]
