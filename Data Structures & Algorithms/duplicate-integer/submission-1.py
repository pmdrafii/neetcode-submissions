class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n=len(nums)
        count={}
        for value in nums:
            count[value]=count.get(value,0)+1
            if count[value]>1:
                return True
        return False        
        