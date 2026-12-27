class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        zerosum=0
        maxwidthsum=0
        widthsum=0
        for i in range(len(customers)):
            if grumpy[i]==0:
                zerosum+=customers[i]
            if grumpy[i]==1:
                widthsum+=customers[i] 
            if i>=minutes:
                if grumpy[i-minutes]==1:
                    widthsum-=customers[i-minutes]
            maxwidthsum=max(maxwidthsum,widthsum)
        return zerosum+maxwidthsum

        