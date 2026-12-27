class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        res=[[1]]
        for i in range(rowIndex):
            newrow=[1]*(len(res[-1])+1)
            if len(newrow)>2:
                prevres=res[-1]
                for j in range(len(prevres)-1):
                    newrow[j+1]=prevres[j]+prevres[j+1]
            res.append(newrow)
        return res[rowIndex]
        