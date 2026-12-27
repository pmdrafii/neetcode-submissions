class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res=[[1]]
        for i in range(numRows-1):
            newrow=[-1]*(len(res[-1])+1)
            newrow[0]=1
            newrow[-1]=1
            if numRows>2:
                prevrow=res[-1]
                for j in range(len(prevrow)-1):
                    newrow[j+1]=prevrow[j]+prevrow[j+1]
            res.append(newrow)
        return res           
        
    