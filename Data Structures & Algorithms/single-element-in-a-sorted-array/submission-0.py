class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        numcount=Counter(nums)
        for key,val in numcount.items():
            if val==1:
                return key
        
        