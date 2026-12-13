class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        l = 0
        mp = {} 
        res = ["infinity"] * (n - k + 1)
        for i in range(k):
            mp[nums[i]] = mp.get(nums[i],0) + 1
        for r in range(k - 1,n):
            if r != k - 1:
                mp[nums[r]] = mp.get(nums[r],0) + 1
            l =  r - k + 1
            res[l] = max(mp)
            mp[nums[l]] -= 1
            if mp[nums[l]] == 0:
                del mp[nums[l]]
        
        return res
            


