class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num=sorted(set(nums))
        if not num:
            return 0
        count=1
        maxcount=1
        m=len(num)
        for i in range(len(num)-1):
            if abs(num[i+1]-num[i])==1:
                count=count+1
                maxcount=max(maxcount,count)
            else:
                count=1    
        return maxcount        



