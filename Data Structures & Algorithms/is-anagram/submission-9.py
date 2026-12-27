class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        char=[0]*26
        for c1,c2 in zip(s,t):
            if c1 in s:
                index=ord(c1)-ord('a')
                char[index]+=1
            if c2 in t:
                index=ord(c2)-ord('a')
                char[index]-=1
        for i in char:
            if i!=0:
                return False
        return True

        

        