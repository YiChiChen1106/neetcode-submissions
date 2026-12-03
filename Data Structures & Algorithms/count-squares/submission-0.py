class CountSquares:

    def __init__(self):
        self.points = Counter()
        

    def add(self, point: List[int]) -> None:
        x,y = point
        self.points[(x,y)] += 1

        

    def count(self, point: List[int]) -> int:
        x,y = point
        res = 0

        for (a,b),cnt in self.points.items():
            if abs(a - x) != abs(b - y) or a == x:
                continue
            
            res += (
                cnt *
                self.points[(x,b)]*
                self.points[(a,y)]
            )
        
        return res
        
