class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        pass
        seen=set()
        total=best=left=0
        for right in range(len(nums)):
            while nums[right] in seen:
                seen.remove(nums[left])
                total=total-nums[left]
                left+=1
            seen.add(nums[right])
            total=total+nums[right]
            best=max(total,best)
        return best
                

       


            
