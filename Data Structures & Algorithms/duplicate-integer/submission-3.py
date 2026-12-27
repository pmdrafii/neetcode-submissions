class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        print(d)
        for key,val in d.items():
            if val>1:
                return True
                break
        return False

        