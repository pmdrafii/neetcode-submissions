class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n=len(nums)
        count = {}
        res=[]
        for value in nums:
            count[value]=count.get(value,0)+1
        for key in count:
            if count[key]>n//3:
                res.append(key)
        return res    

 