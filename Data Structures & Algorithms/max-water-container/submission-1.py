class Solution:
    def maxArea(self, heights: List[int]) -> int:

        n = len(heights)
        l = 0
        r = n - 1
        ans = min(heights[0],heights[n-1]) * (n-1)
        while l < r:
            area = (r - l) * min(heights[l],heights[r])
            ans = max(ans,area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return ans 





        