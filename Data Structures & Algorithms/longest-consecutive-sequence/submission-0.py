class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longs = 0
        seq = set(nums)
        for n in seq:
            if (n - 1) not in seq:
                l = 1
                while (n + l) in seq:
                    l += 1
                longs = max(longs,l)
        return longs
            
