class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dict={}
        for i,num in enumerate(numbers):
            diff=target-num
            if diff in dict:
                return [dict[diff]+1,i+1]
            dict[num]=i
        
        