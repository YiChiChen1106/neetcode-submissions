class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = {}
        count_s1 = {}
        if len(s1) > len(s2):
            return False
        for i in range(len(s1)):
            count_s1[s1[i]] = count_s1.get(s1[i],0) + 1
        
        
        for i in range(len(s1)):
            count[s2[i]] = count.get(s2[i],0) + 1
        if  count == count_s1:
            return True
        for r in range(len(s1),len(s2)):
            count[s2[r]] = count.get(s2[r],0) + 1
            count[s2[r - len(s1)]] -= 1
            if count[s2[r-len(s1)]] == 0:
                del count[s2[r-len(s1)]]
            if  count == count_s1:
                return True
        
        return False


            
        