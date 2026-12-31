class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        size = len(words[0])
        total = len(words) * size

        need = {}
        for word in words:
            need[word] = need.get(word, 0) + 1

        result = []
        for start in range(len(s) - total + 1):
            seen = {}

            for i in range(start, start + total, size):
                piece = s[i: i + size]

                if piece not in need:
                    break

                seen[piece] = seen.get(piece, 0) + 1
                if seen[piece] > need[piece]:
                    break
            else:
                result.append(start)
        return result
