class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count=0
        for index in details:
            print(index[11:13])
            if int(index[11:13])>60:
                count+=1 
        return count
        