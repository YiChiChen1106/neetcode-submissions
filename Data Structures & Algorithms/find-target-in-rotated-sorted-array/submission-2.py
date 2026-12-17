class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] >= nums[l] and nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        min_pos = r
        if min_pos == 0:
            l = 0
            r = n - 1
        elif target >= nums[0]:
            l = 0
            r = min_pos - 1
        else:
            l = min_pos
            r = n - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                return m
        return -1

        