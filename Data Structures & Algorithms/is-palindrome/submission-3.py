class Solution:
    def isPalindrome(self, s: str) -> bool:
        # new=""
        # for i in range(len(s)):
        #     if s[i].isalnum():
        #         new=new+s[i].lower()
        # return  new==new[::-1] 
        l=0
        r=len(s)-1
        while l<=r:
            if not s[l].isalnum():
                l=l+1
            elif not s[r].isalnum():
                r=r-1    
            elif s[l].lower()!=s[r].lower():
                return False
            else:
                l=l+1
                r=r-1
        return True
        
        
