class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        i=0
        l=0
        r=len(nums)
        while l<r:
            nums.append(nums[i])
            l=l+1
            i=i+1
        return nums    
 