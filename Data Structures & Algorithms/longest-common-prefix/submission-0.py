class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        shortest = min(strs, key=len)

        for i,ch in enumerate(shortest):
            for strg in strs:
                if strg[i] != ch:
                    return strg[:i]
        return shortest