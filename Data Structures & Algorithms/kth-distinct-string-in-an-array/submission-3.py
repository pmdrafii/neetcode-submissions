class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        res=[]
        seen={}
        for ch in arr:
            seen[ch]=seen.get(ch,0)+1
        for item,count in seen.items():
            if count==1:
                k=k-1
            if k==0:
                return item    
        # for key,val in seen.items(): 
        #     if val==1:
        #         res.append(key)   
        #     if len(res) == k:
        #         return res[-1]
        return ""    
