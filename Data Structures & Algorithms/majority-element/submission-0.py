class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dict={}
        for n in nums:
            dict[n]=dict.get(n,0)+1
        max_key = max(dict, key=dict.get)
        return max_key
   
        




