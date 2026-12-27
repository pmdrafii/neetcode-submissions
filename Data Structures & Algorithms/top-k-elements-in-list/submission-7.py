class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=Counter(nums)
        count=sorted(count.items(),key=lambda x :x[1],reverse=True)
        print(count)
        res=[]
        for i in range(k):
            key=count[i][0]
            res.append(key)
        return res

     
                 




        