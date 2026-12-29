class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count=0
        hashmap={}
        for num in nums:
            if num in hashmap:
                hashmap[num]+=1
            else:
                hashmap[num]=1
        res=0
        for key,val in hashmap.items():
            res += val * (val - 1) // 2
        return res
        
        