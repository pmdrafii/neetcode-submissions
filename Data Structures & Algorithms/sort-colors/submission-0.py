class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        res1=[]
        res2=[]
        res3=[]
        for i in range(len(nums)):
            if nums[i]==0:
                res1.append(nums[i])
                print(res1)        
        # nums.sort()
            elif nums[i]==1:
                res2.append(nums[i])
            else:
                res3.append(nums[i])
     
        nums [:]= res1 + res2 + res3
        