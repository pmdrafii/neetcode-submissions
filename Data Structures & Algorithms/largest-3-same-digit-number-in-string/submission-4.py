class Solution:
    def largestGoodInteger(self, num: str) -> str:
        count=1
        res=[]
        for i in range(1,len(num)):
            if num[i]==num[i-1]:
                count+=1      
            else:
                if count>=3:
                    res.append(int(3*num[i-1]))
                count=1
        if count>=3:
            res.append(int(3*num[-1]))
        if res:
            ans=str(max(res))
            if ans=="0":
                return "000"
            else:
                return ans
        return ""

      