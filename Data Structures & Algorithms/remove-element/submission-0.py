class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        res=0
        for n in range(len(nums)):
            if nums[n]!=val:
                nums[res]=nums[n]
                res+=1
        return res
                