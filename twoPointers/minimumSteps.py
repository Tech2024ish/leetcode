class Solution:
    def minimumSteps(self, s: str) -> int:
        swaps = 0
        write = 0
        for read in range(len(s)):
            if s[read] == '0':
                swaps += read - write
                write += 1
        return swaps
