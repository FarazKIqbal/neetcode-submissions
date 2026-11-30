class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            sS = ''.join(sorted(s))
            res[sS].append(s)
        return list(res.values())
        