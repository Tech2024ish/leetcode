from collections import Counter
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []

        size = len(words[0])
        num_words = len(words)
        need = Counter(words)
        result = []

        for offset in range(size):
            left = offset
            seen = Counter()
            count = 0

            for right in range(offset, len(s) - size + 1, size):
                word = s[right: right + size]

                if word in need:
                    seen[word] += 1
                    count += 1

                    while seen[word] > need[word]:
                        left_word = s[left: left + size]
                        count -= 1
                        seen[left_word] -= 1
                        left += size

                    if count == num_words:
                        result.append(left)
                else:
                    seen.clear()
                    count = 0
                    left = right + size
        return result
