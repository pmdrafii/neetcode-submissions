from collections import Counter
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        fres=[]
        res=[]
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                res.append(grid[i][j])        
        count=Counter(res)
        for key, value in count.items():
            if value > 1:
                fres.append(key)
        for i in range(1,len(res)+1):
            if i not in res:
                fres.append(i)
        return fres        

