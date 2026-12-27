class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        # ans=[]
        # n=len(s)
        # for i in range(n//2):
        #     s[i],s[n-i-1]=s[n-i-1],s[i]
        # print(s)    
        # return s  
        # for i in range(n):
        #     res=s[n-i-1]
        #     ans.append(res)
        # s=ans
        

        i,j=0,len(s)-1
        while i<j:
            s[i],s[j]=s[j],s[i]
            i+=1
            j-=1

 

        