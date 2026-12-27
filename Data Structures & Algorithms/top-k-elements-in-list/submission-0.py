class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=Counter(nums)
        arr=[[value,key] for key,value in count.items()]
        arr.sort(reverse=True)
        ans=[]
        for i in range(k):
            ans.append(arr[i][1])
        return ans

     
                 




        