from collections import deque


class Solution:
    def shortestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n+1)

        for i, num in enumerate(nums):
            prefix[i+1] = prefix[i] + num

        best = n + 1
        dq = deque()

        for i in range(n+1):
            while dq and prefix[i] - prefix[dq[0]] >= k:
                best = min(best, dq.popleft())

            while dq and prefix[i] < prefix[dq[-1]]:
                dq.pop()

            dq.append(i)
        return best if best < n else -1
