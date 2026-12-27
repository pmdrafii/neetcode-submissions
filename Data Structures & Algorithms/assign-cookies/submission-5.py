class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        n=len(g)
        m=len(s)
        g.sort()
        s.sort()
        count=0
        l=0
        r=0
        while l<n and r<m:
            if s[r]>=g[l]:
                count+=1
                l+=1
                r+=1
            else:
                r+=1

        return count
        