class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        minimum=nums[0]
        profit=0
        for price in nums:
            minimum=min(minimum,price)
            profit=max(profit,price-minimum)
        return profit    
        