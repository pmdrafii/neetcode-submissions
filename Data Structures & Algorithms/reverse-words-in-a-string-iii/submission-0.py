class Solution:
    def reverseWords(self, s: str) -> str:
        res=""
        for string in s.split():
            l=0
            r=len(string)-1
            while l<r:
                string=list(string)
                string[l],string[r]=string[r],string[l]
                l+=1
                r-=1
            res=res+"".join(string)+" "
        return res.strip()
 
       

        
