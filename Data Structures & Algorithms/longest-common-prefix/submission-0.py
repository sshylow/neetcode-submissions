class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first = strs[0]

        for i in range(len(first)):
            for word in strs[1:]:
                # word ended, or its character at i doesn't match
                if i == len(word) or word[i] != first[i]:
                    return first[:i]

        return first