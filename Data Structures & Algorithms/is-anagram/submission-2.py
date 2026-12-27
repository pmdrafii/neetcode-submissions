class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        chararr=[0]*26
        for c in s:
            idx=ord(c)-ord('a')
            chararr[idx]+=1
        for c in t:
            idx=ord(c)-ord('a')
            chararr[idx]-=1
        for i in chararr:
            if i!=0:
                return False
        return True