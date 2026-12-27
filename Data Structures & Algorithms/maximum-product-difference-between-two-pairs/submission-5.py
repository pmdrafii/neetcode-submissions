class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        secmaxi=float('-inf')
        maxi=float('-inf')
        maxi=nums[0]
        for num in nums:
            if num>maxi:
                secmaxi=maxi
                maxi=num
            elif num>secmaxi:
                secmaxi=num
        print(maxi)
        print(secmaxi)
        mini=float('inf')
        secmini=float('inf')
        for num in nums:
            if num < mini:
                secmini = mini
                mini = num
            elif num < secmini :
                secmini = num
        print(secmini)
        print(mini)
        return (secmaxi*maxi)-(secmini*mini)
      
        # nums.sort()
        # return (nums[-1]*nums[-2])-(nums[0]*nums[1])


        
        
        