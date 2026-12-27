class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        # res1=max(nums)
        # res2=min(nums)
        # print(res1,res2)
        # # maxi=nums[0]
        # # for num in nums:
        # #     if num>maxi:
        # #         secmaxi=maxi
        # #         maxi=num
        # # print(secmaxi)
        # mini=nums[0]
        # for num in nums:
        #     if num<mini:
        #         secmini=mini
        #         mini=num
        # print(mini)
        nums.sort()
        return (nums[-1]*nums[-2])-(nums[0]*nums[1])


        
        
        