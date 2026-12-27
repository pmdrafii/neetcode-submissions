class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        a=True
        b=True
        chararr=[0]*26
        for c1,c2 in zip(s,t):
            if a:
                idex=ord(c1)-ord('a')
                chararr[idex]+=1
            if b:
                idex=ord(c2)-ord('a')
                chararr[idex]-=1
        for i in chararr:
            if i!=0:
                return False
        return True

        