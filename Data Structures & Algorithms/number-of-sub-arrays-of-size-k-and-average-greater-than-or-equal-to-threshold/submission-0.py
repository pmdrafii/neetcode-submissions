class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        total=0
        count=0
        for i in range(k):
            total=total+arr[i]
        if total>=threshold*k:
            count+=1
        left=0
        right=k
        while right<len(arr):
            total=total-arr[left]
            total=total+arr[right]
            left+=1
            right+=1
            if total>=threshold*k:
                count+=1
        return count        