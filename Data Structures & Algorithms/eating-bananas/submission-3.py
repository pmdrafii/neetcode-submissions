class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        r=max(piles)
        l=1
        ans=0
        while l<=r:
            mid=(l+r)//2
            total=0
            for i in piles:
                total=total+math.ceil(float(i)/mid)
            if total<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
            




        