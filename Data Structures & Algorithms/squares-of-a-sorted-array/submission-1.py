class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # res=[]
        # for i in range(len(nums)):
        #     res.append(nums[i]**2)
        # return sorted(res)
        res=[]
        l=0
        r=len(nums)-1
        while l<=r:
            if nums[l]*nums[l]>nums[r]*nums[r]:
                res.append(nums[l]*nums[l])
                l+=1
            else:
                res.append(nums[r]*nums[r]) 
                r-=1
        return res[::-1]   
            




        