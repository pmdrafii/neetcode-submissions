class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        res=1
        cur=1
        inc=0
        for i in range(1,len(nums)):
            if nums[i-1]<nums[i]:
                if inc>0:
                    cur+=1
                else:
                    cur=2
                    inc=1    
            elif nums[i-1]>nums[i]:
                if inc<0:
                    cur+=1
                else:
                    cur=2
                    inc=-1    
            else:
                cur=1
                inc=0
            res=max(cur,res)   
        return res     


        