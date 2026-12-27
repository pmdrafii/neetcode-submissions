class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        first={}
        second={}
        words=s.split()
        if len(words)!=len(pattern):
            return False
        for i in range(len(pattern)):
            if pattern[i] in first and first[pattern[i]]!=words[i]or words[i] in second and second[words[i]]!=pattern[i]:
                return False
            first[pattern[i]]=words[i]
            second[words[i]]=pattern[i]
        return True    
      


        