class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        l=1
        r=piles[-1]
        ans=r
        while l<=r:
            mid=(l+r)//2
            total=0
            for pile in piles:
                total=total+math.ceil(float(pile)/mid)
            if total<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans

                



       
        
        