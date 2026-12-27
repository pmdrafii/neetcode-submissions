class Solution:
    def trap(self, height: List[int]) -> int:
        # r=len(height)-1
        # res=0
        # for i in range(r):
        #     for j in range(i+1):
        #         if height[i]<height[j]:
        #             res1=(height[i])**2
        #         elif height[i]>height[j]:
        #             res2=(height[j])**2
        #         else:
        #             res3=(height[i])**2
        #     res=res.append(res1,res2,res3)
        # return max(res)    
        from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        leftMax = 0
        rightMax = 0
        water = 0

        while l < r:
            if height[l] < height[r]:
                if height[l] >= leftMax:
                    leftMax = height[l]
                else:
                    water += leftMax - height[l]
                l += 1
            else:
                if height[r] >= rightMax:
                    rightMax = height[r]
                else:
                    water += rightMax - height[r]
                r -= 1

        return water

                  


                        
        