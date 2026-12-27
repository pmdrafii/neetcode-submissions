class Solution:
    def maxDifference(self, s: str) -> int:
        seen={}
        even=[]
        odd=[]
        for ch in s:
            seen[ch]=seen.get(ch,0)+1
        for key,val in seen.items():
            if val%2==0:
                even.append(val)
            else:
                odd.append(val)
        return max(odd)-min(even)     
        