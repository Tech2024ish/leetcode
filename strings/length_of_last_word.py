class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len(s.split()[-1])


# test case
sol = Solution()
s = "Hello World"
print(sol.lengthOfLastWord(s))
