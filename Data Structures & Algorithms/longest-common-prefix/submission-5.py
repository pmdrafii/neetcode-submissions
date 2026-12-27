class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first=strs[0]
        string=""
        for i in range(len(first)):
            for s in strs:
                if len(s)==i or first[i]!=s[i]:
                    return string
            string=string+first[i]
        return string

        