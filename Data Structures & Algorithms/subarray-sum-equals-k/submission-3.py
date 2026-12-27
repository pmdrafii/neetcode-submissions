class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        prefix=0
        hashmap={0:1}
        for num in nums:
            prefix+=num
            diff=prefix-k
            if diff in hashmap:
                count=count+hashmap[diff]
            hashmap[prefix]=hashmap.get(prefix,0)+1
        return count



        
        