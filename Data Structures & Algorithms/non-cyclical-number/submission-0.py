class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n = self.sumOfSquare(n)
        return True
        
    def sumOfSquare(self,n):
        res = 0
        while n:
            digit = n % 10
            res += digit ** 2
            n //= 10
        
        return res


        