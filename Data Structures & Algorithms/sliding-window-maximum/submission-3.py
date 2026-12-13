from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        for r in range(len(nums)):
            l = r - k + 1
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            if q[0] < l:
                q.popleft()
            if l >= 0:
                res.append(nums[q[0]])
        
        return res
            
            


