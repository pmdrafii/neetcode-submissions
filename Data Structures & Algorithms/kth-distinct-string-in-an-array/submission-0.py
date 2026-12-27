class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        res=[]
        seen={}
        for ch in arr:
            seen[ch]=seen.get(ch,0)+1
        for key,val in seen.items(): 
            if val==1:
                res.append(key)  
            # for i in range(1,len(res)+1):
            #     if i==k:
            #         return res[i] 
            if len(res) == k:
                return res[-1]
        return ""        
