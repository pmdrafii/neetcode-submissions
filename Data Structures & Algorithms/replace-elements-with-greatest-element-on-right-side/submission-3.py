class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        nothing=-1
        for i in range(len(arr)-1,-1,-1):
            newmax=max(arr[i],nothing)
            arr[i]=nothing
            nothing=newmax
        return arr

        