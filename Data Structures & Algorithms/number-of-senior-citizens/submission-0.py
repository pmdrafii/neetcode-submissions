class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count=0
        for string in details:
            num=int(string[11:13])
            if num>60:
                count=count+1
        return count


        