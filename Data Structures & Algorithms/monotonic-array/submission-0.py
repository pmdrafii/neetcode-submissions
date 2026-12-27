class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        res=sorted(nums)
        print(res)
        return res==nums or res[::-1]==nums
        