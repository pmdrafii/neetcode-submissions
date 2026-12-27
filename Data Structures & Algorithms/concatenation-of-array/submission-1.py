class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # arr=[]
        # for i in range (2):
        #     for n in nums:
        #         arr.append(n)
        # return arr  
        n=len(nums)
        for i in range(n):
            nums.append(nums[i])
        return nums
            
    
            