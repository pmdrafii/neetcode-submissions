class Solution:
    def check(self, nums: List[int]) -> bool:
        arr=sorted(nums)
        for x in range(len(nums)):
            if  arr[x:]+arr[:x]==nums:
                return True
                break
        return False        
        