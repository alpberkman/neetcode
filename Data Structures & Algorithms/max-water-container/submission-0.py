class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = 0
        l = 0
        r = len(heights)-1

        while l != r:
            v = min(heights[r], heights[l]) * (r - l)
            if v > ans:
                ans = v
            if heights[r] > heights[l]:
                l += 1
            else:
                r -= 1
        
        return ans