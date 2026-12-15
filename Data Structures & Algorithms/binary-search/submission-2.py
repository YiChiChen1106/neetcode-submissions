class Solution:
    def search(self, nums: List[int], target: int) -> int:
        res = -1
        l = 0
        r = len(nums) - 1
        while l <= r:
            m = (l + r + 1) // 2
            if nums[m] == target:
                res = m
                break
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        
        return res
        