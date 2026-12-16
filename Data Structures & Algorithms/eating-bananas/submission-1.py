class Solution:
    def eat(self,m:int,target:int,piles:List[int])->bool:
        time = 0
        for i in range(len(piles)):
            time += (piles[i] + m - 1) // m
        if time <= target:
            return True
        else:
            return False

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        while l < r:
            m = (l + r ) // 2
            if self.eat(m,h,piles):
                r = m
            else:
                l = m + 1
        return r
    

        