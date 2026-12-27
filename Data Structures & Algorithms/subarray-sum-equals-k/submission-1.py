class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        curr_sum=0
        hashmap={0:1}
        for num in nums:
            curr_sum=curr_sum+num
            diff=curr_sum-k
            if diff in hashmap:
                count=count+hashmap[diff]
            hashmap[curr_sum]=hashmap.get(curr_sum,0)+1
        return count
            
     
            