class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxV = 0
        l, r = 0, len(heights)-1
        while l<r:
            maxV = max(maxV,(r-l) * (min(heights[l],heights[r])))
            if heights[r]<heights[l]:
                r -= 1
            else:
                l += 1
            
        return maxV
