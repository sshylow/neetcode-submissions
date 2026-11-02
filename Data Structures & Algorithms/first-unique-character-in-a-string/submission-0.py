class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = {}

        # count each character
        for char in s:
            counts[char] = counts.get(char, 0) + 1

        # return the index of the first character that appears once
        for i, char in enumerate(s):
            if counts[char] == 1:
                return i

        return -1