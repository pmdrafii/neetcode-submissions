class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res=""    
        str=strs[0]
        for i in range(len(str)):
            for s in strs:
                if i==len(s) or s[i]!=strs[0][i]:
                    return res
            res=res+strs[0][i]
        return res            



                
    