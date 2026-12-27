class Solution:
    def findLucky(self, arr: List[int]) -> int:
        res=[]
        count=Counter(arr)
        for key,value in count.items():
            if key==value:
                res.append(key)
        return max(res) if res else -1
       
              
        