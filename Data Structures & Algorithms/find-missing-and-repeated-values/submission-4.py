from collections import Counter
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        fres=[]
        res=[]
        n=len(grid)
        for i in range(n):
            for j in range(len(grid[i])):
                if grid[i][j] not in res:
                    res.append(grid[i][j])
                else:    
                    fres.append(grid[i][j])
        print(res,fres) 
        for i in range(1,(len(grid)*len(grid))+1):
            if i not in res and i not in fres:
                fres.append(i)    
        return fres         
