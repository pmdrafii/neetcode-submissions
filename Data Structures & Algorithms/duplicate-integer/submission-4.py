class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,val in d.items():
            if val>1:
                return True
                break
        return False

        