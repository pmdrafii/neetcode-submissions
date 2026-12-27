class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        # res=[]
        # for i in range(len(nums)):
        #     for j in range(len(nums)):
        #         if nums[i]==nums[j] and i<j:
        #             res.append([i,j])
        # return len(res)
        # res=[]
        # j=0
        # i=0
        # for j in range(len(nums)):
        #     i=j+1
        #     while i<len(nums):
        #         if nums[i]==nums[j] and i<j:
        #             res.append([i,j])
        #         i+=1
        # return len(res)

        ans=0
        res=0
        count=Counter(nums)
        for key,val in count.items():
            ans=val*(val-1)//2
            print(ans)
            res=res+ans
        return res


                
        