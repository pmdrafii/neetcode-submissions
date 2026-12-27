class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans=float('inf')
        for i in range(len(nums)-k+1):
            arr=nums[i:i+k]
            ans=min(ans,max(arr)-min(arr))
        return ans

        