class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        n = len(height)
        l = 0
        r = n - 1
        height_l_max = height[l]
        height_r_max = height[r]
        res = 0
        while l < r:
            if height_l_max < height_r_max:
                l += 1
                height_l_max = max(height[l],height_l_max)
                res += (height_l_max - height[l])
            else:
                r -= 1
                height_r_max = max(height[r],height_r_max)
                res += (height_r_max - height[r])
        
        return res







        