class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # maxamt=0
        # i=0
        # j=len(heights)-1
        # while i<j:
        #     area=min(heights[i],heights[j])*(j-i)
        #     maxamt=max(maxamt,area)
        #     if heights[i]<heights[j]:
        #         i+=1
        #     else:
        #         j-=1
        # return maxamt  
        res=0    
        for i in range (len(heights)-1):
            for j in range(len(heights)):
                area=min(heights[i],heights[j])*(j-i)
                res=max(res,area)
                j-=1
            i+=1  
        return res      